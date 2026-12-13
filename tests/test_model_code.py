import json
from pathlib import Path
import unittest
from generator.model_code import validate
ROOT=Path(__file__).resolve().parents[1]
class ModelCodeTests(unittest.TestCase):
    def test_every_entry_has_a_code_section_and_sources_match(self):
        rows=json.loads((ROOT/'dist/catalog.json').read_text())
        validate(ROOT/'dist',rows)
    def test_model_tabs_contain_no_inference_drivers(self):
        values=json.loads((ROOT/'dist/model-code.json').read_text())
        for entry in values.values():
            for tab in entry['implementations']:
                with self.subTest(framework=tab['framework'],file=tab['model_name']):
                    for forbidden in ['argparse','samples.csv','pm.sample(', 'NUTS(', 'function main(']:
                        self.assertNotIn(forbidden,tab['code'])
                        self.assertNotIn(forbidden,tab['data'])
if __name__=='__main__':unittest.main()
