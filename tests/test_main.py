import json, subprocess, sys, tempfile, unittest
from pathlib import Path
from main import analyze
ROOT=Path(__file__).resolve().parents[1]
FIXTURE=json.loads((ROOT/'examples/input.json').read_text())
class Tests(unittest.TestCase):
    def test_result_1(self):
        self.assertEqual(analyze(FIXTURE)['drift_ppm'],10.0)
    def test_result_2(self):
        self.assertEqual(analyze(FIXTURE)['offset_range_ms'],10)
    def test_invalid_1(self):
        with self.assertRaises(ValueError): analyze({'samples': []})
    def test_invalid_2(self):
        with self.assertRaises(ValueError): analyze({'samples': [{'reference_ms': 1, 'device_ms': 1}, {'reference_ms': 1, 'device_ms': 2}]})
    def test_invalid_3(self):
        with self.assertRaises(ValueError): analyze({'samples': [{'reference_ms': 1, 'device_ms': 1}, {'reference_ms': 2, 'device_ms': 0}]})
    def test_bad_schema(self):
        with self.assertRaises(ValueError): analyze({})
    def test_cli(self):
        r=subprocess.run([sys.executable,'-B',str(ROOT/'main.py'),str(ROOT/'examples/input.json')],capture_output=True,text=True)
        self.assertEqual(r.returncode,0,r.stderr)
        self.assertEqual(json.loads(r.stdout),analyze(FIXTURE))
    def test_cli_invalid_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'bad.json';p.write_text('{')
            r=subprocess.run([sys.executable,'-B',str(ROOT/'main.py'),str(p)],capture_output=True,text=True)
            self.assertEqual(r.returncode,2)
            self.assertFalse(r.stdout)
    def test_edge_1(self):
        self.assertEqual(analyze({'samples': [{'reference_ms': 0, 'device_ms': 10}, {'reference_ms': 1000000, 'device_ms': 1000000}]})['drift_ppm'],-10.0)
    def test_edge_2(self):
        self.assertEqual(analyze({'samples': [{'reference_ms': 0, 'device_ms': 0}, {'reference_ms': 1000, 'device_ms': 1050}, {'reference_ms': 2000, 'device_ms': 2000}]})['offset_range_ms'],50)
