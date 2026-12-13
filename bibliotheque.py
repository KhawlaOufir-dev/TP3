from contextlib import redirect_stdout
from io import StringIO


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


def capturer_affichage(document):
    """Retourne le texte produit par la methode afficher()."""
    sortie = StringIO()
    with redirect_stdout(sortie):
        document.afficher()
    return sortie.getvalue().strip()


if __name__ == "__main__":
    # Tests automatises integres : constructeurs, attributs, heritage,
    # methodes afficher() et polymorphisme.
    document = Document("Document general", 2020)
    livre = Livre("1984", 1949, "George Orwell")
    magazine = Magazine("Science & Vie", 2023, 456)
    autre_livre = Livre("Le Petit Prince", 1943, "Antoine de Saint-Exupery")

    # Constructeurs et attributs de chaque classe.
    assert document.titre == "Document general"
    assert document.annee == 2020

    assert livre.titre == "1984"
    assert livre.annee == 1949
    assert livre.auteur == "George Orwell"

    assert magazine.titre == "Science & Vie"
    assert magazine.annee == 2023
    assert magazine.numero == 456

    assert autre_livre.titre == "Le Petit Prince"
    assert autre_livre.annee == 1943
    assert autre_livre.auteur == "Antoine de Saint-Exupery"

    # Heritage.
    assert isinstance(livre, Document)
    assert isinstance(magazine, Document)
    assert isinstance(autre_livre, Document)

    # Verification exacte de la methode afficher() de chaque classe.
    assert capturer_affichage(document) == "Document general (2020)"
    assert capturer_affichage(livre) == "Livre: 1984 par George Orwell (1949)"
    assert capturer_affichage(magazine) == "Magazine: Science & Vie No. 456 (2023)"
    assert capturer_affichage(autre_livre) == (
        "Livre: Le Petit Prince par Antoine de Saint-Exupery (1943)"
    )

    # Cas limites : champs vides, annee nulle et numero nul.
    # Aucune validation n'etant definie, ces valeurs sont conservees.
    document_limite = Document("", 0)
    livre_limite = Livre("", 0, "")
    magazine_limite = Magazine("", 0, 0)
    assert document_limite.titre == ""
    assert document_limite.annee == 0
    assert capturer_affichage(document_limite) == " (0)"
    assert capturer_affichage(livre_limite) == "Livre:  par  (0)"
    assert capturer_affichage(magazine_limite) == "Magazine:  No. 0 (0)"

    # Capture exacte du flux standard avec le retour a la ligne.
    sortie_brute = StringIO()
    with redirect_stdout(sortie_brute):
        document.afficher()
    assert sortie_brute.getvalue() == "Document general (2020)\\n"

    # Polymorphisme : chaque objet utilise sa propre version d'afficher().
    documents = [document, livre, magazine, autre_livre]
    affichages_attendus = [
        "Document general (2020)",
        "Livre: 1984 par George Orwell (1949)",
        "Magazine: Science & Vie No. 456 (2023)",
        "Livre: Le Petit Prince par Antoine de Saint-Exupery (1943)",
    ]
    assert [capturer_affichage(doc) for doc in documents] == affichages_attendus

    for doc in documents:
        doc.afficher()

    print("\nTous les tests automatises de l'exercice 2 sont reussis.")
