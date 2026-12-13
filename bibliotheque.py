
class Document:
    def __init__(self, titre, annee):
        self.titre = titre
        self.annee = annee

    def afficher(self):
        print(f"{self.titre} ({self.annee})")


class Livre(Document):
    def __init__(self, titre, annee, auteur):
        super().__init__(titre, annee)
        self.auteur = auteur

    def afficher(self):
        print(
            f"Livre: {self.titre} par {self.auteur} "
            f"({self.annee})"
        )


class Magazine(Document):
    def __init__(self, titre, annee, numero):
        super().__init__(titre, annee)
        self.numero = numero

    def afficher(self):
        print(
            f"Magazine: {self.titre} No. {self.numero} "
            f"({self.annee})"
        )


# Programme principal et tests
if __name__ == "__main__":

    documents = [
        Livre("1984", 1949, "George Orwell"),
        Magazine("Science & Vie", 2023, 456),
        Livre(
            "Le Petit Prince",
            1943,
            "Antoine de Saint-Exupéry"
        )
    ]

    # Affichage polymorphique
    for document in documents:
        document.afficher()

    # Vérification des types et des attributs
    assert len(documents) == 3
    assert documents[0].auteur == "George Orwell"
    assert documents[1].numero == 456
    assert documents[2].titre == "Le Petit Prince"

    print("\nTous les tests de l'exercice 2 sont réussis.")
