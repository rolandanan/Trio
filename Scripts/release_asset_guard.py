#!/usr/bin/env python3
"""Read-only inspection of published public IPA files; never extract or log private values."""
import argparse
import hashlib
import io
import json
import plistlib
import re
import stat
import subprocess
import tempfile
import zipfile
from pathlib import Path, PurePosixPath

FORBIDDEN={'.mobileprovision','.provisionprofile','.p12','.pfx','.p8','.key','.pem','.cer','.der','.sqlite','.sqlite3','.db','.store','.storedata','.realm','.swift','.xcuserstate'}
PRIVATE_KEY=re.compile(rb'-----BEGIN (?:RSA |EC |OPENSSH |DSA |ENCRYPTED )?PRIVATE KEY-----')

def audit(path, _depth=0):
    issues=[]
    if _depth > 3:
        return ['nested archive depth exceeds inspection limit']
    with zipfile.ZipFile(path) as archive:
        members=archive.infolist()
        if len({m.filename for m in members}) != len(members):
            issues.append('duplicate archive members')
        if sum(m.file_size for m in members)>536870912 or any(m.file_size>134217728 for m in members):
            return ['archive exceeds safe inspection limits']
        for member in members:
            name=PurePosixPath(member.filename)
            if name.is_absolute() or '..' in name.parts or '\\' in member.filename:
                issues.append('unsafe archive path'); continue
            if stat.S_ISLNK(member.external_attr>>16): issues.append('symlink in public package')
            if name.suffix.lower() in FORBIDDEN or name.name=='.env' or name.name.startswith('.env.'):
                issues.append('sensitive or source file: '+member.filename)
            if '_CodeSignature' in name.parts: issues.append('signature resources in public package')
            if 'SC_Info' in name.parts or name.suffix.lower() in {'.dsym','.log','.crash','.tmp'} or name.name in {'.DS_Store','.git'}:
                issues.append('development or distribution resource in public package')
            if not member.is_dir():
                data=archive.read(member)
                if PRIVATE_KEY.search(data): issues.append('private key contents: '+member.filename)
                if data.startswith(b'SQLite format 3\x00'): issues.append('database contents: '+member.filename)
                if re.search(rb'/(?:Users|Volumes)/[^\x00\n]{3,160}', data): issues.append('local development path in public package')
                if re.search(rb'(?:ghp_|github_pat_)[A-Za-z0-9_]{20,}', data): issues.append('credential pattern in public package')
                if data.startswith(b'PK\x03\x04'):
                    try:
                        nested = audit(io.BytesIO(data), _depth+1)
                    except (zipfile.BadZipFile, RuntimeError, ValueError):
                        nested = ['invalid nested archive']
                    # Nested archives do not need to contain the application root.
                    issues.extend(x for x in nested if x != 'missing or invalid main Info.plist')
        if archive.testzip() is not None: issues.append('ZIP integrity failure')
        try: info=plistlib.loads(archive.read('Payload/Trio.app/Info.plist'))
        except (KeyError,ValueError,plistlib.InvalidFileException): issues.append('missing or invalid main Info.plist')
        else:
            if info.get('CFBundleIdentifier')!='com.aijuner.trio': issues.append('unexpected application identifier')
    return sorted(set(issues))

def main():
    parser=argparse.ArgumentParser(); group=parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--repo'); group.add_argument('--directory',type=Path)
    args=parser.parse_args(); reports=[]
    def check(path,label,expected=None):
        digest=hashlib.sha256(path.read_bytes()).hexdigest()
        issues=audit(path)
        if expected and expected!='sha256:'+digest: issues.append('GitHub asset digest mismatch')
        reports.append({'asset':label,'sha256':digest,'issues':issues})
    if args.directory:
        for path in args.directory.rglob('*.ipa'): check(path,path.name)
    else:
        if args.repo!='rolandanan/Trio': raise SystemExit('Only the public Trio distribution repository is accepted.')
        result=subprocess.run(['gh','api','--paginate','--slurp','repos/'+args.repo+'/releases?per_page=100'],capture_output=True,text=True,check=True)
        for page in json.loads(result.stdout):
            for release in page:
                if release.get('draft'): continue
                for asset in release['assets']:
                    name=asset['name']
                    if not name.lower().endswith('.ipa'): continue
                    if not re.fullmatch(r'Trio-v[0-9][A-Za-z0-9.+-]*\.ipa',name): raise SystemExit('Unexpected IPA asset filename.')
                    with tempfile.TemporaryDirectory(prefix='trio-public-asset-') as temp:
                        subprocess.run(['gh','release','download',release['tag_name'],'--repo',args.repo,'--pattern',name,'--dir',temp],capture_output=True,check=True)
                        check(Path(temp)/name,name,asset.get('digest'))
    if not reports: raise SystemExit('No public IPA assets were inspected.')
    print(json.dumps(reports,indent=2))
    return int(any(item['issues'] for item in reports))

if __name__=='__main__': raise SystemExit(main())
