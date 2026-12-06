import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import API
import donnee
import produit


class StorageTests(unittest.TestCase):
    def test_missing_file_starts_with_empty_library(self):
        with tempfile.TemporaryDirectory() as directory:
            with patch.object(donnee, "DATA_FILE", Path(directory) / "data.json"):
                self.assertEqual(donnee.charger(), [])

    def test_save_and_load_round_trip(self):
        livres = [{"titre": "Le Petit Prince", "auteur": "Antoine de Saint-Exupéry", "annee": 1943}]
        with tempfile.TemporaryDirectory() as directory:
            with patch.object(donnee, "DATA_FILE", Path(directory) / "data.json"):
                self.assertTrue(donnee.sauvegarder(livres))
                self.assertEqual(donnee.charger(), livres)

    def test_invalid_json_returns_empty_library(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "data.json"
            path.write_text("{invalid", encoding="utf-8")
            with patch.object(donnee, "DATA_FILE", path):
                self.assertEqual(donnee.charger(), [])


class ApiTests(unittest.TestCase):
    @patch("API.requests.get")
    def test_normalizes_search_result(self, get):
        get.return_value.raise_for_status.return_value = None
        get.return_value.json.return_value = {
            "docs": [{"title": "Dune", "author_name": ["Frank Herbert"], "first_publish_year": 1965}]
        }
        self.assertEqual(
            API.chercher_livre("Dune"),
            {"titre": "Dune", "auteur": "Frank Herbert", "annee": 1965},
        )

    def test_empty_title_does_not_make_request(self):
        with patch("API.requests.get") as get:
            self.assertIsNone(API.chercher_livre("  "))
            get.assert_not_called()


class CliTests(unittest.TestCase):
    @patch("produit.donnee.sauvegarder", return_value=True)
    @patch("produit.API.chercher_livre")
    @patch("builtins.input", return_value="Dune")
    def test_adds_and_saves_book(self, _input, search, save):
        livre = {"titre": "Dune", "auteur": "Frank Herbert", "annee": 1965}
        search.return_value = livre
        livres = []
        produit.ajouter_livre(livres)
        self.assertEqual(livres, [livre])
        save.assert_called_once_with([livre])


if __name__ == "__main__":
    unittest.main()
