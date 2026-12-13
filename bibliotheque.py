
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

    # Création des objets
    documents = [
        Livre("1984", 1949, "George Orwell"),
        Magazine("Science & Vie", 2023, 456),
        Livre("Le Petit Prince", 1943, "Antoine de Saint-Exupéry")
    ]

    # Tests des attributs
    assert documents[0].titre == "1984"
    assert documents[0].annee == 1949
    assert documents[0].auteur == "George Orwell"

    assert documents[1].titre == "Science & Vie"
    assert documents[1].numero == 456

    assert documents[2].titre == "Le Petit Prince"
    assert documents[2].auteur == "Antoine de Saint-Exupéry"

    # Test du polymorphisme et des méthodes afficher()
    import io
    from contextlib import redirect_stdout

    resultats_attendus = [
        "Livre: 1984 par George Orwell (1949)",
        "Magazine: Science & Vie No. 456 (2023)",
        "Livre: Le Petit Prince par Antoine de Saint-Exupéry (1943)"
    ]

    for document, resultat in zip(documents, resultats_attendus):
        sortie = io.StringIO()

        with redirect_stdout(sortie):
            document.afficher()

        assert sortie.getvalue().strip() == resultat

    # Affichage des documents
    for document in documents:
        document.afficher()

    print("\nTous les tests de l'exercice 2 sont réussis.")
