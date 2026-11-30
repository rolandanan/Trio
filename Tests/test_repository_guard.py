import importlib.util
import subprocess
import tempfile
import unittest
from pathlib import Path

SCRIPT=Path(__file__).resolve().parents[1]/'Scripts/repository_guard.py'
spec=importlib.util.spec_from_file_location('repository_guard',SCRIPT)
guard=importlib.util.module_from_spec(spec); spec.loader.exec_module(guard)

class RepositoryGuardTests(unittest.TestCase):
    def test_public_legal_documents_do_not_allow_application_source(self):
        for name in ['COPYRIGHT.md', 'SOFTWARE_LICENSE.md', 'THIRD_PARTY_NOTICES.md']:
            self.assertEqual(guard.inspect(name, b'Public legal terms', 'public'), [])
            self.assertTrue(guard.inspect(name, b'import '+b'SwiftUI\nstruct InternalView: View {}', 'public'))
    def test_public_docs_and_real_png_are_allowed(self):
        self.assertEqual(guard.inspect('README.md',b'Trio public download instructions','public'),[])
        self.assertEqual(guard.inspect('assets/icon.png',b'\x89PNG\r\n\x1a\nfixture','public'),[])
    def test_private_application_source_is_not_allowed_publicly(self):
        data=b'import '+b'SwiftUI\nstruct FinanceView: View {}'
        self.assertTrue(guard.inspect('docs/example.md',data,'public'))
        self.assertTrue(guard.inspect('Trio/View.swift',data,'public'))
        self.assertEqual(guard.inspect('Trio/View.swift',data,'source'),[])
    def test_release_packages_and_credentials_do_not_enter_git(self):
        for mode in ['source','public']:
            for path in ['Trio.ipa','device.mobileprovision','identity.p12','.env.production','data.sqlite']:
                self.assertTrue(guard.inspect(path,b'fixture',mode))
    def test_renamed_secret_and_database_are_blocked(self):
        key=b'-----'+b'BEGIN PRIVATE'+b' KEY-----\nfixture\n'
        self.assertIn('private key contents',guard.inspect('docs/note.md',key,'public'))
        self.assertIn('database contents',guard.inspect('README.md',b'SQLite format 3\x00fixture','public'))
    def test_token_values_never_appear_in_diagnostics(self):
        token=b'ghp_'+b'A'*36
        findings=guard.inspect('README.md',token,'public')
        self.assertTrue(findings)
        self.assertNotIn(token.decode(),str(findings))
    def test_binary_and_lfs_cannot_hide_as_public_documentation(self):
        self.assertTrue(guard.inspect('assets/icon.png',b'not a PNG','public'))
        self.assertTrue(guard.inspect('docs/note.md',b'\xff\x00','public'))
        self.assertTrue(guard.inspect('assets/icon.png',b'version https://git-lfs.github.com/spec/v1\n','public'))
    def test_deleted_credentials_remain_blocked_in_history(self):
        with tempfile.TemporaryDirectory(prefix='trio-security-test-') as temp:
            root=Path(temp)
            def git(*args): subprocess.run(['git','-C',str(root),*args],check=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
            git('init','-q'); git('config','user.name','Security fixture'); git('config','user.email','fixture@example.invalid')
            (root/'README.md').write_text('ghp_'+'B'*36)
            git('add','.'); git('commit','-qm','fixture secret')
            (root/'README.md').write_text('clean documentation')
            git('add','.'); git('commit','-qm','remove fixture secret')
            current=subprocess.run(['python3',str(SCRIPT),'--mode','public'],cwd=root,capture_output=True,text=True)
            history=subprocess.run(['python3',str(SCRIPT),'--mode','public','--history'],cwd=root,capture_output=True,text=True)
            self.assertEqual(current.returncode,0); self.assertEqual(history.returncode,1)
            self.assertNotIn('ghp_'+'B'*36,history.stdout)
    def test_symlinks_are_blocked(self):
        with tempfile.TemporaryDirectory(prefix='trio-security-test-') as temp:
            root=Path(temp)
            for args in [('init','-q'),('config','user.name','Security fixture'),('config','user.email','fixture@example.invalid')]:
                subprocess.run(['git','-C',str(root),*args],check=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
            (root/'README.md').symlink_to('/etc/passwd')
            subprocess.run(['git','-C',str(root),'add','.'],check=True)
            result=subprocess.run(['python3',str(SCRIPT),'--mode','public'],cwd=root,capture_output=True,text=True)
            self.assertNotEqual(result.returncode,0)

if __name__=='__main__': unittest.main()
