#!/usr/bin/env python3
"""Unit tests for repository validation and search CLI scripts."""

from __future__ import annotations

import importlib.util
import io
import json
import unittest
from contextlib import redirect_stdout
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent


def load_module(name: str, filename: str):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS_DIR / filename)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


check_refs = load_module("check_refs", "check-refs.py")
search_index = load_module("search_index", "search-index.py")


class TestCheckRefs(unittest.TestCase):
    def test_valid_ayet_refs(self):
        self.assertTrue(check_refs.is_valid_ayet_ref("1:1-7"))
        self.assertTrue(check_refs.is_valid_ayet_ref("2:286"))
        self.assertTrue(check_refs.is_valid_ayet_ref("114:1-6"))

    def test_invalid_ayet_refs(self):
        self.assertFalse(check_refs.is_valid_ayet_ref("0:1"))
        self.assertFalse(check_refs.is_valid_ayet_ref("115:1"))
        self.assertFalse(check_refs.is_valid_ayet_ref("2:25-20"))
        self.assertFalse(check_refs.is_valid_ayet_ref("2:0"))

    def test_repository_passes_validation(self):
        result = check_refs.run_validation()
        self.assertTrue(result["ok"], f"Validation errors: {result['errors']}")
        self.assertGreaterEqual(result["doc_modules"], 8)
        self.assertGreaterEqual(result["unique_ayets"], 58)


class TestSearchIndex(unittest.TestCase):
    def test_normalize_turkish_characters(self):
        self.assertEqual(search_index.normalize("Şebâbet ve İ'câz"), "sebabet ve i'caz")
        self.assertEqual(search_index.normalize("Rûm Sûresi"), "rum suresi")

    def test_search_by_ayet_json(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = search_index.main(["--ayet", "30:2-4", "--json"])
        self.assertEqual(code, 0)
        data = json.loads(buf.getvalue())
        self.assertTrue(len(data["Ayet Haritasi"]) >= 1)
        self.assertTrue(len(data["Kirk Vecih Eslesmeleri"]) >= 1)

    def test_search_by_terim_and_vecih(self):
        indexes = search_index.load_indexes()
        self.assertEqual(len(indexes["kirk_vecih"]), 40)
        terim_hits = search_index.search_rows(indexes["belagat"], "vahdet")
        self.assertGreaterEqual(len(terim_hits), 1)


if __name__ == "__main__":
    unittest.main()
