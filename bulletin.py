SEUIL = 10
MAXIMUM = 10


def saisir_notes():
    notes = []
    while len(notes) < MAXIMUM:
        entree = input(f"Étudiant {len(notes) + 1}, note ou 'stop' : ").strip()
        if entree.lower() == "stop":
            break

        try:
            note = float(entree.replace(",", "."))
        except ValueError:
            print("Valeur incorrecte, merci d'entrer un nombre.")
            continue

        if note < 0 or note > 20:
            print("Une note va de 0 à 20.")
            continue

        notes.append(note)
    else:
        print(f"La limite de {MAXIMUM} notes est atteinte.")
    return notes


def trouver_mention(moyenne):
    if moyenne >= 16:
        return "Très bien"
    if moyenne >= 14:
        return "Bien"
    if moyenne >= 12:
        return "Assez bien"
    if moyenne >= SEUIL:
        return "Passable"
    return "Insuffisant"


notes = saisir_notes()

if not notes:
    print("Aucune note, pas de bulletin.")
else:
    moyenne = sum(notes) / len(notes)

    print()
    for index, note in enumerate(notes, start=1):
        statut = "Admis" if note >= SEUIL else "Refusé"
        ecart = note - moyenne
        print(f"Étudiant {index} : note {note} → {statut} ({ecart:+.1f} par rapport à la moyenne)")

    meilleure = max(notes)
    print()
    print(f"Moyenne de la classe : {moyenne:.2f}")
    print(f"Mention globale      : {trouver_mention(moyenne)}")
    print(f"Meilleure note       : {meilleure} (étudiant {notes.index(meilleure) + 1})")
