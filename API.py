# api.py
# Ce module permet de chercher des livres sur Open Library.

# api.py — chercher un livre via Open Library (sans clé)

import requests

def chercher_livre(titre):
    """
    Cherche un livre par titre sur Open Library.
    Retourne un dictionnaire {titre, auteur, annee} ou None en cas d'échec.
    """
    url = "https://openlibrary.org/search.json"
    params = {
        "title": titre,
        "limit": 1,
        "fields": "title,author_name,first_publish_year"
    }

    try:
        reponse = requests.get(url, params=params, timeout=10)
    except requests.exceptions.RequestException:
        print(" Pas de connexion au réseau.")
        return None

    if reponse.status_code != 200:
        print(" Erreur serveur.")
        return None

    data = reponse.json()

    # Open Library renvoie les résultats dans "docs"
    if "docs" not in data or len(data["docs"]) == 0:
        print(" Livre introuvable.")
        return None

    livre = data["docs"][0]

    # L'auteur est une liste → on prend le premier s'il existe
    auteur = "?"
    if "author_name" in livre and livre["author_name"]:
        auteur = livre["author_name"][0]

    annee = livre.get("first_publish_year", "?")

    return {
        "titre": livre.get("title", "Titre inconnu"),
        "auteur": auteur,
        "annee": annee
    }


# Test rapide (optionnel)
if __name__ == "__main__":
    resultat = chercher_livre("Harry Potter")
    print(resultat)
    def chercher_livre(titre=None, auteur=None):
    params = {"limit": 1, "fields": "title,author_name,first_publish_year"}
    if titre:
        params["title"] = titre
    if auteur:
        params["author"] = auteur
    # ... le reste reste identique 