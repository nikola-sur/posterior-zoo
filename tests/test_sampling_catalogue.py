"""Publication invariants for executable sampling downloads."""
import ast
import json
from pathlib import Path
import unittest
from generator.sampling import validate

ROOT=Path(__file__).resolve().parents[1]
class SamplingCatalogueTests(unittest.TestCase):
    def test_complete_inventory_and_source_hashes(self):
        rows=json.loads((ROOT/'dist/catalog.json').read_text())
        validate(ROOT/'dist',rows)
    def test_standalone_python_downloads_are_executable_programs(self):
        manifest=json.loads((ROOT/'dist/sampling.json').read_text())
        for key,entry in manifest.items():
            for program in entry['implementations']:
                with self.subTest(model=key,framework=program['framework']):
                    path=ROOT/'dist'/program['path'];source=path.read_text()
                    self.assertNotIn('generator.',source)
                    self.assertNotIn('/tmp/',source)
                    self.assertIn('--output',source)
                    if path.suffix=='.py':
                        ast.parse(source)
                        self.assertIn('__main__',source)
                    self.assertNotEqual(program['method'],'Exact expectation')
    def test_published_paths_never_offer_legacy_calculators(self):
        manifest=json.loads((ROOT/'dist/sampling.json').read_text())
        for entry in manifest.values():
            for p in entry['implementations']:
                self.assertTrue(p['path'].startswith('sampling/'))
                self.assertNotIn('log_count', (ROOT/'dist'/p['path']).read_text())

if __name__=='__main__':unittest.main()
