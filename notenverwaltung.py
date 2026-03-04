# einfache Notenverwaltung mit ECTS

liste = []   # speichert {"name": ..., "note": ..., "ects": ...}

while True:

    print("\nNotenverwaltung")
    print("1 Fach eingeben")
    print("2 Gewichteten Durchschnitt berechnen")
    print("3 Fach suchen")
    print("0 Exit")

    wahl = input("Auswahl: ")

    # 1 Fach eingeben
    if wahl == "1":

        name = input("Fachname: ")
        note = float(input("Note: "))
        ects = float(input("ECTS: "))

        fach = {"name": name, "note": note, "ects": ects}
        liste.append(fach)

        print("Gespeichert.")


    # 2 Gewichteter Durchschnitt
    elif wahl == "2":

        if len(liste) == 0:
            print("Keine Fächer vorhanden.")

        else:
            summe = 0
            summe_ects = 0

            for f in liste:
                summe = summe + f["note"] * f["ects"]
                summe_ects = summe_ects + f["ects"]

            durchschnitt = summe / summe_ects

            print("Gewichteter Durchschnitt:", durchschnitt)


    # 3 Fach suchen
    elif wahl == "3":

        suchname = input("Fachname suchen: ")

        gefunden = False

        for f in liste:

            if f["name"] == suchname:

                print("Gefunden:")
                print("Name:", f["name"])
                print("Note:", f["note"])
                print("ECTS:", f["ects"])

                gefunden = True

        if gefunden == False:
            print("Fach nicht gefunden.")


    # Exit
    elif wahl == "0":
        print("Programm beendet.")
        break


    else:
        print("Ungültige Auswahl.")