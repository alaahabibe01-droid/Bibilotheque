"""Open Library Search API client."""

import requests

SEARCH_URL = "https://openlibrary.org/search.json"


def chercher_livre(titre):
    """Search Open Library by title and return normalized book data or None."""
    titre = str(titre).strip()
    if not titre:
        print("Veuillez entrer un titre non vide.")
        return None

    params = {
        "title": titre,
        "limit": 1,
        "fields": "title,author_name,first_publish_year",
    }

    try:
        response = requests.get(SEARCH_URL, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.Timeout:
        print("La recherche a dépassé le délai autorisé. Réessayez.")
        return None
    except requests.exceptions.RequestException as erreur:
        print(f"Impossible de contacter Open Library : {erreur}")
        return None
    except ValueError:
        print("Open Library a renvoyé une réponse JSON invalide.")
        return None

    documents = data.get("docs", []) if isinstance(data, dict) else []
    if not documents:
        print("Livre introuvable.")
        return None

    livre = documents[0]
    auteurs = livre.get("author_name") or []
    return {
        "titre": livre.get("title") or "Titre inconnu",
        "auteur": auteurs[0] if auteurs else "Auteur inconnu",
        "annee": livre.get("first_publish_year") or "?",
    }


if __name__ == "__main__":
    resultat = chercher_livre("Harry Potter")
    print(resultat)
