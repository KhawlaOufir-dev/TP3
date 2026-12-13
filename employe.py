
class Employe:
    def __init__(self, nom, salaire_base):
        self.nom = nom
        self.salaire_base = salaire_base

    def salaire_total(self):
        return self.salaire_base

    def __str__(self):
        return f"{self.nom} gagne {self.salaire_total()} €"


class Manager(Employe):
    def __init__(self, nom, salaire_base, prime):
        super().__init__(nom, salaire_base)
        self.prime = prime

    def salaire_total(self):
        return self.salaire_base + self.prime


class Developpeur(Employe):
    def __init__(self, nom, salaire_base, technologie):
        super().__init__(nom, salaire_base)
        self.technologie = technologie

    def salaire_total(self):
        bonus = 500 if self.technologie == "Python" else 300
        return self.salaire_base + bonus


# Programme principal et tests
if __name__ == "__main__":

    # Création des objets
    e = Employe("Alice", 2000)
    m = Manager("Bob", 2500, 800)
    d = Developpeur("Charlie", 2200, "Python")

    # Test des salaires
    assert e.salaire_total() == 2000
    assert m.salaire_total() == 3300
    assert d.salaire_total() == 2700

    # Test de la technologie autre que Python
    d2 = Developpeur("David", 2200, "Java")
    assert d2.salaire_total() == 2500

    # Test de l'affichage
    assert str(e) == "Alice gagne 2000 €"
    assert str(m) == "Bob gagne 3300 €"
    assert str(d) == "Charlie gagne 2700 €"

    # Affichage des résultats
    for personne in [e, m, d]:
        print(personne)

    print("\nTous les tests de l'exercice 1 sont réussis.")
