# Gestion de Bibliothèque

Application Python permettant de rechercher des livres avec l'API Open Library et de les sauvegarder dans une bibliothèque locale au format JSON.

L'interface web située dans `Graphique/` propose aussi une bibliothèque enregistrée dans le navigateur.

## Fonctionnalités

- Rechercher un livre par titre
- Afficher les livres enregistrés
- Éviter les doublons
- Sauvegarder les données dans `data.json`
- Interface web responsive avec filtre et suppression

## Prérequis

- Python 3.9 ou supérieur
- Une connexion Internet

## Installation

Depuis la racine du projet :

```bash
python -m pip install -r requirements.txt
```

## Utilisation

Lancer l'application en ligne de commande :

```bash
python produit.py
```

Ouvrir l'interface web :

```text
Graphique/interface.html
```

Vous pouvez aussi lancer un serveur local depuis la racine :

```bash
python -m http.server 8000
```

Puis ouvrir http://localhost:8000/Graphique/interface.html

## Structure

- `API.py` : recherche Open Library
- `donnee.py` : chargement et sauvegarde JSON
- `produit.py` : menu interactif en ligne de commande
- `Graphique/interface.html` : interface web
- `Graphique/design.css` : styles
- `Graphique/function.js` : interactions et stockage navigateur
- `requirements.txt` : dépendances Python

## API utilisée

Open Library Search API : https://openlibrary.org/search.json
