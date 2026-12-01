import hashlib,importlib.util,json,re,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('sync',ROOT/'Scripts/sync_release_docs.py');sync=importlib.util.module_from_spec(spec);spec.loader.exec_module(sync)
class ReleaseDocsTests(unittest.TestCase):
 def release(self,v='v9.8.7'):
  return {'tag_name':v,'draft':False,'prerelease':False,'assets':[{'name':'Trio-'+v+'.ipa','browser_download_url':'https://github.com/rolandanan/Trio/releases/download/'+v+'/Trio-'+v+'.ipa'},*({'name':n} for n in ['Trio-'+v+'.ipa.sha256','Trio-'+v+'.ipa.sha256.sig','Trio-release-ed25519.pub.txt'])]}
 def test_only_stable_official_asset_is_accepted(self):
  self.assertIn('v9.8.7',sync.render_release(self.release()))
  for field in ['draft','prerelease']:
   d=self.release();d[field]=True
   with self.assertRaises(ValueError):sync.render_release(d)
  d=self.release();d['assets'][0]['browser_download_url']='https://example.invalid/package'
  with self.assertRaises(ValueError):sync.render_release(d)
 def test_missing_or_internal_version_is_rejected(self):
  for v in ['v1.3.1 Build 10','v1.3.1-preview','v1.3.1;echo bad']:
   with self.assertRaises(ValueError):sync.render_release(self.release(v))
  d=self.release();d['assets']=[]
  with self.assertRaises(ValueError):sync.render_release(d)
 def test_public_key_pin_matches_both_documents(self):
  digest=hashlib.sha256((ROOT/'docs/Trio-release-ed25519.pub.txt').read_bytes()).hexdigest()
  for name in ['README.md','SECURITY.md']:
   self.assertIn(digest,(ROOT/name).read_text())
   self.assertIn((ROOT/'docs/Trio-release-ed25519.pub.txt').read_text().strip(),(ROOT/name).read_text())
 def test_managed_block_changes_without_touching_other_content(self):
  with tempfile.TemporaryDirectory() as t:
   r=Path(t);(r/'docs').mkdir();(r/'README.md').write_text('prefix\n<!-- release-current:start -->\nold\n<!-- release-current:end -->\nsuffix');(r/'docs/INSTALLATION.md').write_text('当前公开版本：old');(r/'CHANGELOG.md').write_text('# 更新日志\n\n')
   self.assertTrue(sync.synchronize(r,self.release(),True));self.assertIn('old',(r/'README.md').read_text())
   sync.synchronize(r,self.release());self.assertTrue((r/'README.md').read_text().endswith('suffix'));self.assertEqual(sync.synchronize(r,self.release(),True),[])
 def test_preview_notice_survives_until_matching_stable_release(self):
  with tempfile.TemporaryDirectory() as t:
   r=Path(t);(r/'docs').mkdir()
   (r/'README.md').write_text('<!-- preview-release:start v9.8.7 -->preview<!-- preview-release:end -->\n<!-- release-current:start -->\nold\n<!-- release-current:end -->')
   (r/'docs/INSTALLATION.md').write_text('当前公开版本：old\n<!-- preview-release:start v9.8.7 -->preview<!-- preview-release:end -->');(r/'CHANGELOG.md').write_text('# 更新日志\n\n')
   sync.synchronize(r,self.release('v9.8.6'));self.assertIn('preview-release:start',(r/'README.md').read_text())
   sync.synchronize(r,self.release());self.assertNotIn('preview-release:start',(r/'README.md').read_text());self.assertNotIn('preview-release:start',(r/'docs/INSTALLATION.md').read_text())
 def test_workflow_actions_are_immutable(self):
  for p in list((ROOT/'.github/workflows').glob('*.yml'))+list((ROOT/'.github/workflows').glob('*.yaml')):
   for value in re.findall(r'^\s*uses:\s*([^\s#]+)',p.read_text(),re.M):
    if not value.startswith('./'):self.assertRegex(value,r'@([a-f0-9]{40})$')
if __name__=='__main__':unittest.main()
