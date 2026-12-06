# Gestion de Bibliothèque

Une petite application en français pour rechercher des livres via l'API Open Library et gérer une bibliothèque personnelle. Elle comprend une application Python en ligne de commande et une interface web autonome.

## Fonctionnalités

- Rechercher des livres par titre avec Open Library.
- Ajouter des livres et éviter les doublons dans la version Python.
- Sauvegarder la bibliothèque Python dans `data.json`.
- Parcourir, filtrer, ajouter et retirer des livres dans l'interface web.
- L'interface web conserve les données localement dans le navigateur (`localStorage`). La bibliothèque web et le fichier Python `data.json` sont indépendants.

## Prérequis

- Python 3.9 ou supérieur pour la version en ligne de commande.
- Une connexion Internet pour rechercher des livres.

## Installation et lancement (Python)

À la racine du dépôt, installez la dépendance puis lancez le programme :

```bash
python -m pip install -r requirements.txt
python produit.py
```

Choisissez 1 pour afficher les livres, 2 pour rechercher et ajouter, ou 3 pour quitter. Les livres sont enregistrés dans `data.json` à la racine.

## Lancer l'interface web

Ouvrez `Graphique/interface.html` dans un navigateur. Si votre navigateur limite certaines fonctionnalités sur les fichiers locaux, lancez à la racine :

```bash
python -m http.server 8000
```

Puis rendez-vous sur http://localhost:8000/Graphique/interface.html. L'interface web enregistre les livres sur cet appareil et dans ce navigateur uniquement; elle ne partage pas les données avec la version Python.

## Tests

Lancez les tests intégrés avec :

```bash
python -m unittest discover -s tests -v
```

## Fichiers principaux

- `API.py` : client Open Library.
- `donnee.py` : lecture et écriture de `data.json`.
- `produit.py` : application Python en ligne de commande.
- `Graphique/interface.html` : interface web.
- `Graphique/function.js` : recherche, filtrage et stockage web.
- `Graphique/design.css` : présentation responsive.

## Source des données

Open Library Search API : https://openlibrary.org/search.json
