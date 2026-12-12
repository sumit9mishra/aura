import hashlib,sys,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
from compare import check,measure,verify_model
class Smoke(unittest.TestCase):
    def test_hot(self):
        with self.assertRaises(RuntimeError): check(1,3000)
    def test_unknown(self):
        with self.assertRaises(RuntimeError): check(-1,3000)
    def test_low(self):
        with self.assertRaises(RuntimeError): check(0,767)
    def test_response(self):
        with patch('compare.memory',side_effect=lambda _path,key:4096 if key=='MemAvailable' else 16):
            r=measure([sys.executable,'-c','print("Generation: 3.4 t/s")'],lambda:0)
        self.assertEqual(r['generation_tps'],3.4)
    def test_timeout(self):
        with patch('compare.memory',side_effect=lambda _path,key:4096 if key=='MemAvailable' else 16):
            with self.assertRaises(TimeoutError): measure([sys.executable,'-c','import time;time.sleep(5)'],lambda:0,.1)
    def test_abort(self):
        with patch('compare.memory',side_effect=lambda _path,key:4096 if key=='MemAvailable' else 16):
            with self.assertRaisesRegex(RuntimeError,'thermal'): measure([sys.executable,'-c','import time;time.sleep(5)'],iter([0,1]).__next__)
    def test_failure(self):
        with patch('compare.memory',side_effect=lambda _path,key:4096 if key=='MemAvailable' else 16):
            with self.assertRaisesRegex(RuntimeError,'CLI exit'): measure([sys.executable,'-c','exit(1)'],lambda:0)
    def test_baseline_hash_verified(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/'model.gguf'; path.write_bytes(b'known-model')
            expected=hashlib.sha256(b'known-model').hexdigest()
            self.assertEqual(verify_model(path,expected,11),expected)
            with self.assertRaisesRegex(ValueError,'size'):
                verify_model(path,expected,10)
            with self.assertRaisesRegex(ValueError,'SHA-256'):
                verify_model(path,'0'*64)
