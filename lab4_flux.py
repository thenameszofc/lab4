def valider_note():
    try:
        note = float(input("Note de l'étudiant sur 20 : ").replace(",", "."))
    except ValueError:
        print("Saisie invalide.")
        return

    if note < 0 or note > 20:
        print("Une note va de 0 à 20.")
    elif note >= 10:
        print("Admis")
    elif note >= 8:
        print("Rattrapage")
    else:
        print("Refusé")


def repeter_messages():
    compteur = 0
    message = ""
    while message.lower() != "stop":
        message = input("Message (ou 'stop') : ").strip()
        if message and message.lower() != "stop":
            compteur += 1
            print(f"Message n°{compteur} : {message}")
    print(f"Terminé, {compteur} message(s) reçu(s).")


def table_multiplication():
    try:
        nombre = int(input("Table de quel nombre ? "))
    except ValueError:
        print("Il faut un nombre entier.")
        return

    for i in range(1, 11):
        print(f"{nombre} x {i:>2} = {nombre * i}")

    print("Compte à rebours :", end=" ")
    for i in range(5, 0, -1):
        print(i, end=" ")
    print("fini !")


def lister_matieres():
    matieres = ["Maths", "Physique", "Python", "Anglais"]
    for numero, matiere in enumerate(matieres, start=1):
        print(f"{numero}. {matiere}")


while True:
    print()
    print("1. Valider une note        (if / elif / else)")
    print("2. Répéter des messages    (while)")
    print("3. Table de multiplication (for et range)")
    print("4. Liste des matières      (enumerate)")
    print("0. Quitter")
    choix = input("Exercice : ").strip()
    print()

    if choix == "1":
        valider_note()
    elif choix == "2":
        repeter_messages()
    elif choix == "3":
        table_multiplication()
    elif choix == "4":
        lister_matieres()
    elif choix == "0":
        print("Au revoir !")
        break
    else:
        print("Choisis un numéro entre 0 et 4.")
