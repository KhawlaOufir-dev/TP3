# TP – Héritage et Polymorphisme en Python

## 1. Présentation du projet

Ce projet porte sur les concepts d'héritage et de polymorphisme dans le langage Python.

Il comprend deux exercices pratiques permettant de comprendre comment créer des classes dérivées, réutiliser les fonctionnalités d'une classe mère et redéfinir des méthodes pour obtenir des comportements spécifiques.

## 2. Structure du projet

```text
TP_Heritage_Python/
│
├── employe.py
├── bibliotheque.py
└── README.md
```

## 3. Description des exercices

### Exercice 1 – Gestion des employés

**Fichier :** `employe.py`

Cet exercice consiste à créer une hiérarchie de classes permettant de gérer différents types d'employés et de calculer leurs salaires.

**Classes implémentées :**

- `Employe` : classe mère contenant le nom et le salaire de base.
- `Manager` : classe dérivée qui ajoute une prime au salaire de base.
- `Developpeur` : classe dérivée qui calcule un bonus selon la technologie utilisée.

**Fonctionnalités :**

- Initialisation des attributs avec `__init__()`.
- Réutilisation du constructeur parent avec `super()`.
- Redéfinition de la méthode `salaire_total()`.
- Affichage personnalisé avec `__str__()`.
- Utilisation du polymorphisme pour calculer les salaires de différents employés.

**Résultat attendu :**

```text
Alice gagne 2000 €
Bob gagne 3300 €
Charlie gagne 2700 €
```

### Exercice 2 – Gestion d'une bibliothèque

**Fichier :** `bibliotheque.py`

Cet exercice consiste à créer une hiérarchie de classes pour représenter différents types de documents dans une bibliothèque.

**Classes implémentées :**

- `Document` : classe mère contenant le titre et l'année de publication.
- `Livre` : classe dérivée ajoutant l'auteur.
- `Magazine` : classe dérivée ajoutant le numéro du magazine.

**Fonctionnalités :**

- Héritage entre les classes.
- Initialisation des attributs avec `super().__init__()`.
- Redéfinition de la méthode `afficher()`.
- Utilisation du polymorphisme à travers une collection hétérogène de documents.

**Résultat attendu :**

```text
Livre: 1984 par George Orwell (1949)
Magazine: Science & Vie No. 456 (2023)
Livre: Le Petit Prince par Antoine de Saint-Exupéry (1943)
```

## 4. Technologies utilisées

- **Langage :** Python 3.
- **Paradigme :** Programmation orientée objet.
- **Environnement :** Visual Studio Code, PyCharm ou tout autre éditeur Python.

Aucune bibliothèque externe n'est nécessaire.

## 5. Prérequis

- Python 3.8 ou une version ultérieure.
- Un éditeur de code Python.
- Un terminal pour exécuter les scripts.

## 6. Instructions d'exécution

Depuis le répertoire principal du projet, exécuter les commandes suivantes :

**Exercice 1 :**

```bash
python employe.py
```

**Exercice 2 :**

```bash
python bibliotheque.py
```

Chaque fichier contient un bloc principal `if __name__ == "__main__":` permettant d'exécuter directement le programme de démonstration.

## 7. Tests et vérification

Les programmes principaux contiennent des jeux de données permettant de vérifier directement le comportement des classes.

Pour vérifier le premier exercice, lancer :

```bash
python employe.py
```

Vérifier que les salaires affichés correspondent aux valeurs attendues :
- Employe : 2000 €.
- Manager : 3300 €.
- Developpeur : 2700 €.

Pour vérifier le deuxième exercice, lancer :

```bash
python bibliotheque.py
```

Vérifier que les trois documents sont affichés avec leurs informations spécifiques.

**Remarque :** ces exercices utilisent des programmes de démonstration intégrés. Aucun fichier de tests unitaires automatisés n'est fourni.

## 8. Récapitulatif des notions étudiées

| Notion | Exercice 1 | Exercice 2 |
|---|---|---|
| Classe mère | Employe | Document |
| Classes filles | Manager, Developpeur | Livre, Magazine |
| Héritage | Oui | Oui |
| `super()` | Oui | Oui |
| Redéfinition de méthodes | `salaire_total()` | `afficher()` |
| Polymorphisme | Oui | Oui |

## 9. Conclusion

Ce TP permet de comprendre les mécanismes fondamentaux de l'héritage et du polymorphisme en Python.

Les deux exercices montrent comment organiser le code autour de classes mères et de classes dérivées, réutiliser les constructeurs avec `super()` et adapter le comportement des méthodes grâce à la redéfinition.

Ces concepts facilitent la réutilisation du code, sa maintenance et son extension.