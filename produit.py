import api
import donnees


def afficher_livres(livres):
    if not livres:
        print("Aucun livre enregistré pour le moment.")
        return

    print("\n--- Bibliothèque enregistrée ---")
    for index, livre in enumerate(livres, start=1):
        titre = livre.get("titre", "Titre inconnu")
        auteur = livre.get("auteur", "Auteur inconnu")
        annee = livre.get("annee", "?")
        print(f"{index}. {titre} — {auteur} ({annee})")


def ajouter_livre(livres):
    titre = input("Titre du livre à chercher : ").strip()
    if not titre:
        print("Veuillez entrer un titre non vide.")
        return

    livre = api.chercher_livre(titre)
    if livre is None:
        print("Livre non ajouté.")
        return

    # Évite d'ajouter deux fois exactement le même livre (même titre et auteur)
    for existant in livres:
        if (
            existant.get("titre", "").lower() == livre.get("titre", "").lower()
            and existant.get("auteur", "").lower() == livre.get("auteur", "").lower()
        ):
            print("Ce livre est déjà dans votre bibliothèque.")
            return

    livres.append(livre)
    donnees.sauvegarder(livres)
    print(f"Ajouté : {livre['titre']} ({livre['auteur']}, {livre['annee']})")


def main():
    livres = donnees.charger()

    while True:
        print("\n=== Gestion de Bibliothèque ===")
        print("1) Afficher les livres enregistrés")
        print("2) Chercher et ajouter un livre")
        print("3) Quitter")

        choix = input("Votre choix : ").strip()

        if choix == "1":
            afficher_livres(livres)
        elif choix == "2":
            ajouter_livre(livres)
        elif choix == "3":
            print("À bientôt !")
            break
        else:
            print("Choix invalide. Entrez 1, 2 ou 3.")


if __name__ == "__main__":
    main() 