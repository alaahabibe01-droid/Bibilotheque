import json
import os

FICHIER = "data.json"


def charger():
    """Charge la liste des livres depuis le fichier JSON."""
    if not os.path.exists(FICHIER):
        return []

    try:
        with open(FICHIER, "r", encoding="utf-8") as fichier:
            donnees = json.load(fichier)
            # S'assure que le contenu est bien une liste
            return donnees if isinstance(donnees, list) else []
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def sauvegarder(livres):
    """Enregistre la liste des livres dans le fichier JSON."""
    with open(FICHIER, "w", encoding="utf-8") as fichier:
        json.dump(livres, fichier, ensure_ascii=False, indent=2)