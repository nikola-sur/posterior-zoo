import json
from pathlib import Path
import tempfile
import unittest
from generator.model_specifications import build

ROOT=Path(__file__).resolve().parents[1]
class SpecificationPublication(unittest.TestCase):
    def test_public_explanations_reproduce_without_review_inputs(self):
        # Rebuilding explanations must need only the scientific catalogue and
        # their two public authoring files, never internal review metadata.
        with tempfile.TemporaryDirectory() as d:
            out=Path(d)
            rows=json.loads((ROOT/'dist/catalog.json').read_text())
            for row in rows:
                row.pop('catalogue_audit',None)
                row.pop('reference_audit',None)
            (out/'catalog.json').write_text(json.dumps(rows))
            build(out)
            self.assertEqual(json.loads((out/'model-specifications.json').read_text()),
                             json.loads((ROOT/'dist/model-specifications.json').read_text()))
            self.assertNotIn('review_note',(out/'model-specifications.json').read_text())
