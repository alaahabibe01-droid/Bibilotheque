
# api.py
# Ce module permet de chercher des livres sur Open Library.

import requests


def chercher_livre(titre):

    url = "https://openlibrary.org/search.json"

    params = {
        "title": titre,
        "limit": 5
    }

    try:
        reponse = requests.get(url, params=params, timeout=10)

    except requests.exceptions.RequestException:
        print("Pas de connexion au reseau.")
        return None

    if reponse.status_code != 200:
        print("Erreur serveur :", reponse.status_code)
        return None

    data = reponse.json()

    if "docs" not in data or len(data["docs"]) == 0:
        print("Livre introuvable.")
        return None

    livre = data["docs"][0]

    return {
        "titre": livre.get("title", "Inconnu"),
        "auteur": livre.get("author_name", ["Inconnu"])[0],
        "annee": livre.get("first_publish_year", "Inconnue")
    }
