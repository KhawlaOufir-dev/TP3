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


if __name__ == "__main__":
    # Tests automatises integres : constructeurs, attributs, heritage,
    # methodes redefinies, polymorphisme et affichage.
    employe = Employe("Alice", 2000)
    manager = Manager("Bob", 2500, 800)
    dev_python = Developpeur("Charlie", 2200, "Python")
    dev_java = Developpeur("David", 2200, "Java")
    dev_autre = Developpeur("Emma", 1800, "C++")

    # Constructeurs et attributs de chaque classe.
    assert employe.nom == "Alice"
    assert employe.salaire_base == 2000

    assert manager.nom == "Bob"
    assert manager.salaire_base == 2500
    assert manager.prime == 800

    assert dev_python.nom == "Charlie"
    assert dev_python.salaire_base == 2200
    assert dev_python.technologie == "Python"
    assert dev_java.technologie == "Java"

    # Heritage.
    assert isinstance(manager, Employe)
    assert isinstance(dev_python, Employe)
    assert isinstance(dev_java, Employe)

    # Methode salaire_total() pour chaque comportement.
    assert employe.salaire_total() == 2000
    assert manager.salaire_total() == 3300
    assert dev_python.salaire_total() == 2700
    assert dev_java.salaire_total() == 2500
    assert dev_autre.salaire_total() == 2100

    # Methode __str__() pour chaque classe concrete.
    assert str(employe) == "Alice gagne 2000 €"
    assert str(manager) == "Bob gagne 3300 €"
    assert str(dev_python) == "Charlie gagne 2700 €"
    assert str(dev_java) == "David gagne 2500 €"

    # Polymorphisme : meme appel sur des objets de classes differentes.
    equipe = [employe, manager, dev_python, dev_java, dev_autre]
    salaires_attendus = [2000, 3300, 2700, 2500, 2100]
    assert [personne.salaire_total() for personne in equipe] == salaires_attendus

    for personne in equipe:
        print(personne)

    print("\nTous les tests automatises de l'exercice 1 sont reussis.")
