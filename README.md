# TP – Héritage et polymorphisme en Python

## 1. Présentation

Ce projet présente les notions d'héritage, de redéfinition de méthodes et de polymorphisme en Python au travers de deux exercices.

## 2. Structure

~~~text
TP3/
├── employe.py
├── bibliotheque.py
└── README.md
~~~

## 3. Exercice 1 – Gestion des employés

Fichier : `employe.py`

- `Employe` : classe mère avec le nom et le salaire de base.
- `Manager` : ajoute une prime au salaire de base.
- `Developpeur` : ajoute un bonus selon la technologie (500 € pour Python, 300 € pour les autres technologies).
- `salaire_total()` : méthode redéfinie dans les classes dérivées.
- `__str__()` : affiche le nom et le salaire total.

Le bloc principal contient des assertions qui vérifient les attributs, l'héritage, les salaires, l'affichage et le polymorphisme pour plusieurs profils.

## 4. Exercice 2 – Gestion d'une bibliothèque

Fichier : `bibliotheque.py`

- `Document` : classe mère avec le titre et l'année.
- `Livre` : ajoute l'auteur et redéfinit `afficher()`.
- `Magazine` : ajoute le numéro et redéfinit `afficher()`.

Le bloc principal vérifie les attributs, l'héritage, le résultat exact de chaque méthode `afficher()` et le polymorphisme sur une collection de documents.

## 5. Prérequis

- Python 3.8 ou version ultérieure.
- Aucune dépendance externe : seuls des modules de la bibliothèque standard sont utilisés.

Vérifier la version :

~~~bash
python --version
~~~

Sur certains systèmes, utiliser `python3`.

## 6. Exécution et tests automatisés intégrés

Depuis le répertoire du projet :

~~~bash
python employe.py
python bibliotheque.py
~~~

Chaque fichier possède un bloc `if __name__ == "__main__":` qui exécute une démonstration et une série d'assertions automatisées. Si une assertion échoue, Python interrompt le programme avec une erreur `AssertionError`. Si tous les tests passent, un message de réussite est affiché.

**Attention :** les assertions Python peuvent être désactivées avec l'option `-O`. Pour effectuer la vérification normale, lancer les commandes ci-dessus sans cette option.

## 7. Couverture des vérifications

| Élément vérifié | Employés | Bibliothèque |
|---|---|---|
| Constructeurs et attributs | Oui | Oui |
| Héritage et relation parent/enfant | Oui | Oui |
| Méthodes redéfinies | `salaire_total()` | `afficher()` |
| Affichage | `__str__()` | Sortie exacte de `afficher()` |
| Polymorphisme sur une collection | Oui | Oui |
| Plusieurs cas de test | Python, Java, C++ | Document, Livre, Magazine |

## 8. Conclusion

Les deux exercices mettent en pratique l'héritage et le polymorphisme. Les assertions intégrées aux programmes principaux contrôlent automatiquement les comportements attendus des classes et de leurs méthodes, sans bibliothèque de test supplémentaire.
