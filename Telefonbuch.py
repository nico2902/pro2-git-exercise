# Telefonbuch Programm

# Liste für Telefonbuch
telefonbuch = []

# (a) Eingabe von Namen und Telefonnummern
while True:
    
    name = input("Name eingeben (oder x zum Beenden): ")
    
    if name == "x":
        break
    
    telefon = input("Telefonnummer eingeben: ")
    
    telefonbuch.append([name, telefon])


# (b) Alphabetisch sortieren und ausgeben
telefonbuch.sort()

print("\nTelefonbuch (alphabetisch):")

for eintrag in telefonbuch:
    print(eintrag[0], "-", eintrag[1])


# (c) Suchfunktion
def suche(liste):
    
    name = input("\nName zum Suchen eingeben: ")
    
    for eintrag in liste:
        if eintrag[0] == name:
            print("Telefonnummer:", eintrag[1])
            return
    
    print("Name nicht gefunden")


# Suche ausführen
suche(telefonbuch)