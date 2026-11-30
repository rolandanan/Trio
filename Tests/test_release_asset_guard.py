import importlib.util
import io
import plistlib
import tempfile
import unittest
import zipfile
from pathlib import Path

SCRIPT=Path(__file__).resolve().parents[1]/'Scripts/release_asset_guard.py'
spec=importlib.util.spec_from_file_location('release_asset_guard',SCRIPT)
guard=importlib.util.module_from_spec(spec); spec.loader.exec_module(guard)

class ReleaseAssetGuardTests(unittest.TestCase):
    def package(self,extra=None,bundle='com.aijuner.trio'):
        temp=tempfile.TemporaryDirectory(prefix='trio-release-security-'); self.addCleanup(temp.cleanup)
        path=Path(temp.name)/'fixture.ipa'
        with zipfile.ZipFile(path,'w') as archive:
            archive.writestr('Payload/Trio.app/Info.plist',plistlib.dumps({'CFBundleIdentifier':bundle,'CFBundleVersion':'7'}))
            for name,data in (extra or {}).items(): archive.writestr(name,data)
        return path
    def test_sanitized_package_is_accepted(self): self.assertEqual(guard.audit(self.package()),[])
    def test_profiles_keys_databases_and_sources_are_rejected(self):
        for name in ['embedded.mobileprovision','identity.p12','data.sqlite','Private.swift','_CodeSignature/CodeResources']:
            self.assertTrue(guard.audit(self.package({'Payload/Trio.app/'+name:b'fixture'})))
    def test_renamed_private_key_and_unsafe_paths_are_rejected(self):
        secret=b'-----'+b'BEGIN PRIVATE'+b' KEY-----\nfixture\n'
        issues=guard.audit(self.package({'Payload/Trio.app/note.txt':secret,'../escape':b'fixture'}))
        self.assertTrue(any('private key contents' in x for x in issues)); self.assertIn('unsafe archive path',issues)
        self.assertNotIn(secret.decode(),str(issues))
    def test_unexpected_application_is_rejected(self):
        self.assertIn('unexpected application identifier',guard.audit(self.package(bundle='com.example.other')))
    def test_nested_archive_cannot_hide_signing_material(self):
        data=io.BytesIO()
        with zipfile.ZipFile(data,'w') as archive:
            archive.writestr('nested/identity.p12',b'fixture')
        self.assertTrue(guard.audit(self.package({'Payload/Trio.app/resources.zip':data.getvalue()})))
    def test_local_paths_are_reported_without_value(self):
        value=b'/'+b'Users/'+b'fictional-user/project'
        issues=guard.audit(self.package({'Payload/Trio.app/binary':value}))
        self.assertIn('local development path in public package',issues)
        self.assertNotIn(value.decode(),str(issues))
    def test_distribution_and_debug_resources_are_rejected(self):
        for name in ['SC_Info/receipt','.DS_Store','debug.log']:
            self.assertTrue(guard.audit(self.package({'Payload/Trio.app/'+name:b'fixture'})))

if __name__=='__main__': unittest.main()
