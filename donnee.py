import json
from pathlib import Path

DATA_FILE = Path(__file__).resolve().with_name("data.json")


def charger():
    """Charge la bibliothèque depuis data.json, ou retourne une liste vide."""
    if not DATA_FILE.exists():
        return []

    try:
        with DATA_FILE.open("r", encoding="utf-8") as fichier:
            donnees = json.load(fichier)
    except json.JSONDecodeError:
        print("Erreur : data.json contient du JSON invalide.")
        return []
    except OSError as erreur:
        print(f"Erreur lors de la lecture de data.json : {erreur}")
        return []

    if not isinstance(donnees, list):
        print("Erreur : data.json doit contenir une liste de livres.")
        return []

    return donnees


def sauvegarder(livres):
    """Sauvegarde la bibliothèque dans data.json."""
    if not isinstance(livres, list):
        raise TypeError("livres doit être une liste")

    try:
        with DATA_FILE.open("w", encoding="utf-8") as fichier:
            json.dump(livres, fichier, ensure_ascii=False, indent=2)
    except OSError as erreur:
        print(f"Erreur lors de l'écriture de data.json : {erreur}")
        return False

    return True


# Compatibilité avec l'ancien nom de fonction.
charger_donnees = charger
