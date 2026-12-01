#!/usr/bin/env python3
"""Synchronize only public stable release metadata; never builds or publishes releases."""
import argparse,json,re,subprocess
from pathlib import Path

def render_release(release):
    version=release.get('tag_name','')
    if release.get('draft') or release.get('prerelease') or not re.fullmatch(r'v\d+\.\d+\.\d+',version):raise ValueError('Only a published stable SemVer release is accepted')
    name='Trio-'+version+'.ipa'
    names={a.get('name') for a in release.get('assets',[])}
    if not {name,name+'.sha256',name+'.sha256.sig','Trio-release-ed25519.pub.txt'} <= names:raise ValueError('Missing formal release verification files')
    assets=[a for a in release.get('assets',[]) if a.get('name')==name]
    expected='https://github.com/rolandanan/Trio/releases/download/'+version+'/'+name
    if len(assets)!=1 or assets[0].get('browser_download_url')!=expected:raise ValueError('Missing or unexpected official IPA asset')
    return f'当前公开正式版本：**Trio {version}**\n\n**[下载最新 IPA]({expected})**'

def synchronize(root,release,check=False):
    block=render_release(release);version=release['tag_name']
    updates={}
    p=root/'README.md';old=p.read_text();new,n=re.subn(r'(?s)(<!-- release-current:start -->\n).*?(\n<!-- release-current:end -->)',lambda m:m[1]+block+m[2],old)
    if n!=1:raise ValueError('Expected one managed README release block')
    preview=re.search(r'(?s)<!-- preview-release:start v(\d+\.\d+\.\d+) -->.*?<!-- preview-release:end -->\n?',new)
    if preview and tuple(map(int,version[1:].split('.')))>=tuple(map(int,preview[1].split('.'))):
        new=new[:preview.start()]+new[preview.end():]
    if new!=old:updates[p]=new
    p=root/'docs/INSTALLATION.md';old=p.read_text();new,n=re.subn(r'当前公开版本：.*',f'当前公开版本：**{version}**。下载入口以[最新正式 Release](https://github.com/rolandanan/Trio/releases/latest)为准。',old)
    if n!=1:raise ValueError('Expected one installation version line')
    preview=re.search(r'(?s)<!-- preview-release:start v(\d+\.\d+\.\d+) -->.*?<!-- preview-release:end -->\n?',new)
    if preview and tuple(map(int,version[1:].split('.')))>=tuple(map(int,preview[1].split('.'))):
        new=new[:preview.start()]+new[preview.end():]
    if new!=old:updates[p]=new
    # Release notes are user-written, never injected as executable content.
    p=root/'CHANGELOG.md';old=p.read_text()
    if not re.search(r'^## '+re.escape(version)+r'(?:\s|$)',old,re.M):
        title=f'## {version}\n\n正式版本及更新说明见[官方 Release](https://github.com/rolandanan/Trio/releases/tag/{version})。\n\n'
        updates[p]=old.replace('# 更新日志\n\n','# 更新日志\n\n'+title,1)
    if not check:
        for p,text in updates.items():p.write_text(text)
    return [str(p.relative_to(root)) for p in updates]

def main():
    p=argparse.ArgumentParser();p.add_argument('--check',action='store_true');a=p.parse_args()
    release=json.loads(subprocess.check_output(['gh','api','repos/rolandanan/Trio/releases/latest'],text=True))
    changed=synchronize(Path(__file__).resolve().parents[1],release,a.check)
    print(json.dumps({'version':release['tag_name'],'changed':changed}))
    return int(a.check and bool(changed))
if __name__=='__main__':raise SystemExit(main())
