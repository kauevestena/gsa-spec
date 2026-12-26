import csv
import hashlib
import io
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GLOSSARY = ROOT / "fixtures/original-bilingual-glossary/0.1.0/glossary.csv"
ORIGINAL_BLOB = "ac30cc1b1b7f39c352438739a47784cc9dda4df0"
COLUMNS = ["term_id", "pt_BR", "en_US", "definition_pt_BR",
           "definition_en_US", "usage_note"]


class OriginalBilingualGlossaryTest(unittest.TestCase):
    def test_original_bytes_and_bilingual_rows(self):
        raw = GLOSSARY.read_bytes()
        object_header = f"blob {len(raw)}\0".encode("ascii")
        self.assertEqual(hashlib.sha1(object_header + raw).hexdigest(), ORIGINAL_BLOB)
        reader = csv.DictReader(io.StringIO(raw.decode("utf-8")))
        self.assertEqual(reader.fieldnames, COLUMNS)
        rows = list(reader)
        self.assertEqual(len(rows), 31)
        self.assertEqual(len({row["term_id"] for row in rows}), 31)
        for row in rows:
            self.assertEqual(set(row), set(COLUMNS))
            self.assertTrue(all(isinstance(value, str) and value.strip()
                                for value in row.values()))

    def test_stable_terms_and_original_language(self):
        with GLOSSARY.open(encoding="utf-8", newline="") as handle:
            entries = {row["term_id"]: row for row in csv.DictReader(handle)}
        self.assertEqual(entries["quality_control"]["pt_BR"], "controle de qualidade")
        self.assertEqual(entries["quality_control"]["en_US"], "quality control")
        self.assertIn("CQ em PT-BR e QC em EN-US", entries["quality_control"]["usage_note"])
        self.assertIn("não possui código EPSG", entries["datum"]["usage_note"])
        self.assertIn("Nunca exibir PPK", entries["ppk"]["usage_note"])
        self.assertIn("pontos/m²", entries["density"]["usage_note"])
        self.assertIn("não é uma ação hostil", entries["attention"]["usage_note"])
