"""Command-line library manager."""

import API
import donnee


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

    livre = API.chercher_livre(titre)
    if livre is None:
        print("Livre non ajouté.")
        return

    cle_livre = (livre.get("titre", "").casefold(), livre.get("auteur", "").casefold())
    for existant in livres:
        cle_existante = (
            str(existant.get("titre", "")).casefold(),
            str(existant.get("auteur", "")).casefold(),
        )
        if cle_existante == cle_livre:
            print("Ce livre est déjà dans votre bibliothèque.")
            return

    livres.append(livre)
    if donnee.sauvegarder(livres):
        print(f"Ajouté : {livre['titre']} ({livre['auteur']}, {livre['annee']})")


def main():
    livres = donnee.charger()

    while True:
        print("\n=== Gestion de Bibliothèque ===")
        print("1) Afficher les livres enregistrés")
        print("2) Chercher et ajouter un livre")
        print("3) Quitter")

        try:
            choix = input("Votre choix : ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nÀ bientôt !")
            break

        if choix == "1":
            afficher_livres(livres)
        elif choix == "2":
            try:
                ajouter_livre(livres)
            except (EOFError, KeyboardInterrupt):
                print("\nRecherche annulée.")
        elif choix == "3":
            print("À bientôt !")
            break
        else:
            print("Choix invalide. Entrez 1, 2 ou 3.")


if __name__ == "__main__":
    main()
