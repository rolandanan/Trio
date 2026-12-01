#!/usr/bin/env python3
"""Check Git objects without printing secret contents or changing repository data."""
import argparse
import io
import json
import re
import subprocess
import sys
from pathlib import PurePosixPath

BLOCKED = {'.ipa', '.p12', '.pfx', '.p8', '.pem', '.key', '.cer', '.der',
           '.mobileprovision', '.provisionprofile', '.sqlite', '.sqlite3', '.db',
           '.realm', '.store', '.storedata', '.zip', '.tgz', '.gz', '.xcuserstate'}
ROOT_TEXT = {'README.md', 'CHANGELOG.md', 'LICENSE', 'PRIVACY.md', 'SECURITY.md',
             '.gitignore', '.gitleaks.toml', 'SHA256SUMS.txt', 'COPYRIGHT.md', 'SOFTWARE_LICENSE.md', 'THIRD_PARTY_NOTICES.md'}
PUBLIC_CODE = {'Scripts/repository_guard.py', 'Tests/test_repository_guard.py', '.githooks/pre-push',
               'Scripts/release_asset_guard.py', 'Tests/test_release_asset_guard.py', 'Scripts/sync_release_docs.py', 'Tests/test_release_docs_guard.py'}
MEDIA = {'.png': b'\x89PNG\r\n\x1a\n', '.jpg': b'\xff\xd8', '.jpeg': b'\xff\xd8',
         '.gif': b'GIF8', '.webp': b'RIFF'}
TOKENS = re.compile(rb'(?:gh[pousr]_[A-Za-z0-9]{36,}|github_pat_[A-Za-z0-9_]{60,}|AKIA[A-Z0-9]{16}|sk-proj-[A-Za-z0-9_-]{30,})')
PEM = re.compile(rb'-----BEGIN (?:RSA |EC |OPENSSH |DSA |ENCRYPTED )?PRIVATE KEY-----')
SWIFT = re.compile(rb'(?m)^\s*(?:import\s+(?:SwiftUI|SwiftData|UIKit)\b|@Model\b|(?:struct|class)\s+\w+[^\n]*:\s*(?:View|App)\b)')

def git(*args, data=None):
    return subprocess.run(['git', *args], input=data, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True).stdout

def public_path(path):
    name=PurePosixPath(path)
    if path in ROOT_TEXT or path in PUBLIC_CODE: return True
    if path.startswith('.github/'): return name.suffix in {'.yml','.yaml','.md','.json'}
    if path.startswith('docs/'): return name.suffix in {'.md','.txt'}
    if path.startswith(('assets/','screenshots/')): return name.suffix.lower() in MEDIA or name.suffix=='.md'
    return False

def inspect(path, data, mode):
    name=PurePosixPath(path); issues=[]
    if name.suffix.lower() in BLOCKED or any(x.endswith(('.xcarchive','.xcresult','.xcodeproj','.xcworkspace')) for x in name.parts):
        # Xcode project/workspace sources belong only in the private source repository.
        if mode=='public' or name.suffix.lower() in BLOCKED: issues.append('forbidden artifact or credential file')
    if name.name=='.env' or (name.name.startswith('.env.') and name.name not in {'.env.example','.env.sample'}): issues.append('environment file')
    if data.startswith(b'SQLite format 3\x00'): issues.append('database contents')
    if PEM.search(data): issues.append('private key contents')
    if TOKENS.search(data): issues.append('credential token pattern')
    if mode=='public':
        if not public_path(path): issues.append('outside public distribution allowlist')
        if SWIFT.search(data): issues.append('private Apple application source')
        if data.startswith(b'version https://git-lfs.github.com/spec/v1'): issues.append('uninspected LFS object')
        magic=MEDIA.get(name.suffix.lower())
        if magic and not data.startswith(magic): issues.append('media extension does not match contents')
        if name.suffix.lower() in {'.md','.txt','.py','.yml','.yaml','.json'}:
            try: data.decode('utf-8')
            except UnicodeDecodeError: issues.append('binary content disguised as text')
    return sorted(set(issues))

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--mode', choices=['public','source'],required=True)
    parser.add_argument('--history',action='store_true')
    args=parser.parse_args()
    object_paths={}
    if args.history:
        for row in git('rev-list','--objects','--all').decode().splitlines():
            parts=row.split(' ',1)
            if len(parts)==2: object_paths.setdefault(parts[0],set()).add(parts[1])
    else:
        for row in git('ls-files','-s','-z').split(b'\0'):
            if row:
                metadata,path=row.split(b'\t',1); mode,oid,_=metadata.decode().split()
                object_paths.setdefault(oid,set()).add(path.decode())
    object_ids=list(object_paths)
    info=git('cat-file','--batch-check=%(objecttype) %(objectname) %(objectsize)',
             data=('\n'.join(object_ids)+'\n').encode()).decode().splitlines() if object_ids else []
    blobs=[]; findings=[]
    for row in info:
        kind,oid,size=row.split()
        if kind!='blob': continue
        if int(size)>8_388_608:
            for path in object_paths[oid]: findings.append({'file':path,'issue':'oversized Git blob; use reviewed Release assets'})
        else: blobs.append(oid)
    if blobs:
        stream=io.BytesIO(git('cat-file','--batch',data=('\n'.join(blobs)+'\n').encode()))
        for expected in blobs:
            oid,kind,size=stream.readline().decode().split()
            assert oid==expected and kind=='blob'
            data=stream.read(int(size)); assert stream.read(1)==b'\n'
            for path in object_paths[oid]:
                findings.extend({'file':path,'issue':issue} for issue in inspect(path,data,args.mode))
    for row in git('ls-files','-s','-z').split(b'\0'):
        if row and row.startswith(b'120000 '):
            _,path=row.split(b'\t',1)
            findings.append({'file':path.decode(),'issue':'symlink requires explicit security review'})
    if findings:
        # Paths and categories only; values, source snippets and matches stay private.
        print(json.dumps({'result':'blocked','findings':findings},ensure_ascii=False,indent=2))
        return 1
    print('Repository guard passed: '+str(len(blobs))+' Git blobs checked ('+args.mode+').')
    return 0

if __name__=='__main__': sys.exit(main())
