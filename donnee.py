
import json

def charger_donnees():
    try:
        with open("data.json", "r", encoding="utf-8") as fichier:
            donnees = json.load(fichier)

        if not donnees:
            print("Le fichier JSON est vide.")
            return None

        return donnees

    except FileNotFoundError:
        print("Erreur : fichier data.json introuvable.")

    except json.JSONDecodeError:
        print("Erreur : le fichier JSON est invalide.")

    except PermissionError:
        print("Erreur : accès au fichier refusé.")

    return None


# Programme principal
donnee = charger_donnees()

if donnee is not None:
    print("Données chargées avec succès !")
    print(donnee)

    if isinstance(donnee, dict):
        print("Nom :", donnee.get("name", "Inconnu"))
        print("Age :", donnee.get("age", "Inconnu"))
def main():
    donnee = charger_donnees()
    if donnee is not None:
        print("Données chargées avec succès !")
        print(donnee)

if __name__ == "__main__":
    main()