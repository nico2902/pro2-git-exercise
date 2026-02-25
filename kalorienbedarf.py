def berechne_kalorienbedarf(gewicht, groesse, alter, geschlecht):
    
    if geschlecht == "Mann":
        kalorien = 66.5 + 13.7 * gewicht + 500 * groesse - 6.8 * alter
    
    elif geschlecht == "Frau":
        kalorien = 655 + 9.6 * gewicht + 180 * groesse - 4.7 * alter
    
    else:
        return "Ungültiges Geschlecht"
    
    return kalorien


# Testbeispiele
print(berechne_kalorienbedarf(75, 1.80, 40, "Mann"))
print(berechne_kalorienbedarf(60, 1.65, 40, "Frau"))