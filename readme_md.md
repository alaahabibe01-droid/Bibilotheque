# Gestion de Bibliothèque

Application Python en ligne de commande permettant de rechercher des livres en ligne via une API, de les enregistrer localement dans un fichier JSON et de consulter sa bibliothèque personnelle.

## API utilisée

Open Library (Search API) — https://openlibrary.org/search.json

## Installation

Assurez-vous d'avoir Python 3 installé, puis installez la bibliothèque `requests` :

```
pip install requests

```

## Utilisation

Placez tous les fichiers dans le même dossier, puis lancez le programme principal :

```
python produit.py

```

## Architecture du projet

* `donnee.py` : lecture et sauvegarde des livres dans le fichier `data.json`

* `API.py` : interrogation de l'API Open Library et gestion des erreurs réseau

* `produit.py` : menu interactif permettant d'afficher, rechercher et ajouter des livres

## Équipe

* Muslim: module `donnee.py`

* Roubee : module `API.py`

* Alaa : menu principal `produit.py`