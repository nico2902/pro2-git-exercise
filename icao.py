ICAO = {
    "A": "Alfa",   "B": "Bravo",   "C": "Charlie", "D": "Delta",  "E": "Echo",
    "F": "Foxtrot","G": "Golf",    "H": "Hotel",   "I": "India",  "J": "Juliett",
    "K": "Kilo",   "L": "Lima",    "M": "Mike",    "N": "November","O": "Oscar",
    "P": "Papa",   "Q": "Quebec",  "R": "Romeo",   "S": "Sierra", "T": "Tango",
    "U": "Uniform","V": "Victor",  "W": "Whiskey", "X": "X-ray",  "Y": "Yankee",
    "Z": "Zulu"
}
def umlaute(text):
    text =  text.replace("ä", "ae").replace("Ä", "Ae")
    text =  text.replace("ö", "oe").replace("Ö", "Oe")
    text =  text.replace("ü", "ue").replace("Ü", "Ue")
    return text

def buchstabieren(wort):
    wort_original = wort
    wort = umlaute(wort)
    
    
    teile = []
    for character in wort:
        character = character.upper()
        
        if character not in ICAO:
            print(f"Kann {wort_original} nicht buchstabieren, da '{character}' nicht definiert wurde.")
            return
        
        teile.append(ICAO[character])
    
    print("-".join(teile)) #verbindet mehrere Strings in einen (- ist das Trennzeichen)
    
wort = input("Welches Wort soll ich buchstabieren? ")
buchstabieren(wort)