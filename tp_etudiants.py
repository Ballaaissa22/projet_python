"""Starter pour le TP noté : Gestion d'étudiants en POO.

Consignes :
- compléter les fonctions demandées dans l'énoncé,
- ne pas modifier la logique de la classe `Etudiant`,
- utiliser la liste `etudiants` et un menu console.

Astuce : si vous importez `Etudiant` depuis `cours1105.py`, pensez que ce fichier exécute du code en bas de page.
"""


class Etudiant:
    nb_etudiants = 0

    def __init__(self, nom: str, age: int = 18, genre: str = None):
        self.nom = nom
        self.age = age
        self._genre = genre
        Etudiant.nb_etudiants += 1

    def saluer(self):
        print(f"Bonjour {self.nom} !")

    @classmethod
    def nb_etudiant(cls):
        print(f"Nombre total d'étudiants : {cls.nb_etudiants}")


etu_01 = Etudiant("MBACKE", 22)
etu_02 = Etudiant("SOW", 16)
etu_03 = Etudiant("NDIAYE", 23)

etudiants = [etu_01, etu_02, etu_03]


def afficher_menu():
    print("\n" + "=" * 40)
    print("      GESTION DES ETUDIANTS")
    print("1. Lister les étudiants")
    print("2. Saluer un étudiant")
    print("3. Modifier l'âge d'un étudiant")
    print("4. Ajouter un étudiant")
    print("5. Supprimer un étudiant")
    print("6. Afficher le nombre total d'étudiants")
    print("7. Quitter")
    print("=" * 40)


def choisir_index(etudiants):
    if not etudiants:
        print("Aucun étudiant enregistré.")
        return None

    for i, e in enumerate(etudiants):
        print(f"{i + 1}. {e.nom} - {e.age} ans")

    try:
        choix = int(input("Choisissez un numéro : "))
        if 1 <= choix <= len(etudiants):
            return choix - 1
        else:
            print("Numéro invalide.")
            return None
    except ValueError:
        print("Veuillez saisir un nombre.")
        return None


def lister_etudiants(etudiants):
    if not etudiants:
        print("Aucun étudiant enregistré.")
        return

    print("\nListe des étudiants :")
    for e in etudiants:
        print(f"-> {e.nom} - {e.age} ans")


def saluer_etudiant(etudiants):
    index = choisir_index(etudiants)

    if index is not None:
        etudiants[index].saluer()


def modifier_age(etudiants):
    index = choisir_index(etudiants)

    if index is not None:
        try:
            nouvel_age = int(input("Nouvel âge : "))
            etudiants[index].age = nouvel_age
            print("Âge modifié avec succès.")
        except ValueError:
            print("Âge invalide.") 


def ajouter_etudiant(etudiants):
    nom = input("Nom : ").strip().upper()

    if not nom:
        print("Le nom ne peut pas être vide.")
        return

    try:
        age = int(input("Âge : "))
    except ValueError:
        print("Âge invalide.")
        return

    genre = input("Genre : ").strip()

    nouvel_etudiant = Etudiant(nom, age, genre)
    etudiants.append(nouvel_etudiant)

    print(f"{nom} a été ajouté avec succès.")


def supprimer_etudiant(etudiants):
    index = choisir_index(etudiants)

    if index is not None:
        supprime = etudiants.pop(index)
        Etudiant.nb_etudiants -= 1
        print(f"{supprime.nom} a été supprimé.")


def afficher_compteur():
    Etudiant.nb_etudiant()


def main():
    while True:
        afficher_menu()

        choix = input("Votre choix : ").strip()

        if choix == "1":
            lister_etudiants(etudiants)

        elif choix == "2":
            saluer_etudiant(etudiants)

        elif choix == "3":
            modifier_age(etudiants)

        elif choix == "4":
            ajouter_etudiant(etudiants)

        elif choix == "5":
            supprimer_etudiant(etudiants)

        elif choix == "6":
            afficher_compteur()

        elif choix == "7":
            print("\nAu revoir !")
            break

        else:
            print("Choix invalide.")


if __name__ == "__main__":
    main()