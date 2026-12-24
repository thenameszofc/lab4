# Bulletin de notes

Lab 4 du cours *Introduction à Python*, sur les conditions et les boucles.

## Le bulletin

`bulletin.py` lit jusqu'à 10 notes, s'arrête quand on tape `stop`, puis affiche le résultat de chaque étudiant et de la classe.

```text
> python bulletin.py
Étudiant 1, note ou 'stop' : 15
Étudiant 2, note ou 'stop' : 8,5
Étudiant 3, note ou 'stop' : 13
Étudiant 4, note ou 'stop' : stop

Étudiant 1 : note 15.0 → Admis (+2.8 par rapport à la moyenne)
Étudiant 2 : note 8.5 → Refusé (-3.7 par rapport à la moyenne)
Étudiant 3 : note 13.0 → Admis (+0.8 par rapport à la moyenne)

Moyenne de la classe : 12.17
Mention globale      : Assez bien
Meilleure note       : 15.0 (étudiant 1)
```

Une lettre ou une note hors de 0 à 20 est refusée, et la question est posée à nouveau.

## Les exercices

`lab4_flux.py` regroupe les quatre premières étapes dans un menu :

1. Valider une note avec `if`, `elif` et `else`
2. Répéter des messages avec `while`
3. Afficher une table de multiplication avec `for` et `range()`
4. Numéroter une liste avec `enumerate()`

## Où trouver chaque notion dans bulletin.py

| Mot-clé | Son rôle ici |
|---|---|
| `while` | Demander des notes tant qu'il y en a moins de 10 |
| `break` | Sortir quand on tape `stop` |
| `continue` | Reposer la question après une erreur |
| `else` de la boucle | Prévenir que la limite est atteinte |
| `for` et `enumerate()` | Afficher les étudiants avec leur numéro |
