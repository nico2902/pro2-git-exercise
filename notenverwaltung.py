# notenverwaltung.py
# Einfache Notenverwaltung mit ECTS (Textmenü)
# Speichert Fächer + Note + ECTS, berechnet gewichteten Schnitt,
# Top 3 / Flop 3 und Suche.

from typing import List, Dict, Optional

Fach = Dict[str, float | str]  # {"name": str, "note": float, "ects": float}


def eingabe_float(prompt: str, min_val: float = 0.0, max_val: Optional[float] = None) -> float:
    while True:
        try:
            x = float(input(prompt).replace(",", "."))
            if x < min_val:
                print(f"Bitte eine Zahl >= {min_val} eingeben.")
                continue
            if max_val is not None and x > max_val:
                print(f"Bitte eine Zahl <= {max_val} eingeben.")
                continue
            return x
        except ValueError:
            print("Ungültige Eingabe. Bitte eine Zahl eingeben (z.B. 5.0).")


def fachname_eingeben() -> str:
    while True:
        name = input("Fachname: ").strip()
        if name:
            return name
        print("Bitte einen Fachnamen eingeben.")


def fach_hinzufuegen(faecher: List[Fach]) -> None:
    print("\n--- Fach hinzufügen ---")
    name = fachname_eingeben()

    # Note: in CH oft 1.0 bis 6.0 (anpassen falls bei euch anders)
    note = eingabe_float("Note (z.B. 5.0): ", min_val=1.0, max_val=6.0)

    ects = eingabe_float("ECTS (z.B. 3): ", min_val=0.0)

    faecher.append({"name": name, "note": note, "ects": ects})
    print("✅ Gespeichert.\n")


def gewichteter_schnitt(faecher: List[Fach]) -> Optional[float]:
    total_ects = sum(float(f["ects"]) for f in faecher)
    if total_ects == 0:
        return None
    return sum(float(f["note"]) * float(f["ects"]) for f in faecher) / total_ects


def einfacher_schnitt(faecher: List[Fach]) -> Optional[float]:
    if not faecher:
        return None
    return sum(float(f["note"]) for f in faecher) / len(faecher)


def notendurchschnitt_ausgeben(faecher: List[Fach]) -> None:
    print("\n--- Durchschnitt ---")
    if not faecher:
        print("Noch keine Fächer erfasst.\n")
        return

    gs = gewichteter_schnitt(faecher)
    es = einfacher_schnitt(faecher)

    # Für die ECTS-Aufgabe ist der gewichtete Schnitt entscheidend
    if gs is None:
        print("Gewichteter Schnitt nicht möglich (Summe ECTS = 0).")
    else:
        print(f"📌 Gewichteter Schnitt (ECTS): {gs:.2f}")

    print(f"📌 Einfacher Schnitt (nur Noten): {es:.2f}\n")


def top_oder_flop_ausgeben(faecher: List[Fach], top: bool = True) -> None:
    if not faecher:
        print("\nNoch keine Fächer erfasst.\n")
        return

    sortiert = sorted(faecher, key=lambda f: float(f["note"]), reverse=top)
    auswahl = sortiert[:3]

    titel = "Drei besten Fächer" if top else "Drei schlechtesten Fächer"
    print(f"\n--- {titel} ---")

    for f in auswahl:
        print(f"- {f['name']}: Note {float(f['note']):.2f}, ECTS {float(f['ects']):.1f}")

    # Durchschnitt zu den 3 Fächern (einfacher Schnitt, weil Aufgabenblatt so formuliert)
    avg = einfacher_schnitt(auswahl)
    print(f"📌 Durchschnitt dieser 3 Fächer: {avg:.2f}\n")


def fach_suchen(faecher: List[Fach]) -> None:
    print("\n--- Suche ---")
    if not faecher:
        print("Noch keine Fächer erfasst.\n")
        return

    such = input("Suchbegriff (Fachname oder Teil davon): ").strip().lower()
    treffer = [f for f in faecher if such in str(f["name"]).lower()]

    if not treffer:
        print("❌ Keine Treffer.\n")
        return

    print("✅ Treffer:")
    for f in treffer:
        print(f"- {f['name']}: Note {float(f['note']):.2f}, ECTS {float(f['ects']):.1f}")

    # Gewichteter Schnitt über die Treffer (macht Sinn und passt zur Bonus/ECTS-Idee)
    gs = gewichteter_schnitt(treffer)
    if gs is None:
        print("📌 Gewichteter Schnitt zu Treffern nicht möglich (Summe ECTS = 0).\n")
    else:
        print(f"📌 Gewichteter Schnitt (ECTS) zu Treffern: {gs:.2f}\n")


def menu() -> None:
    faecher: List[Fach] = []

    while True:
        print("Notenverwaltung")
        print("-----------------")
        print("1 ... Fächer mit zugehörigen Noten eingeben")
        print("2 ... Notendurchschnitt berechnen")
        print("3 ... Drei besten Fächer mit Noten ausgeben und den zugehörigen Notendurchschnitt berechnen.")
        print("4 ... Drei schlechtesten Fächer mit Noten ausgeben und den zugehörigen Notendurchschnitt berechnen.")
        print("5 ... Bonus: Nach Fächern suchen und den zugehörigen Notendurchschnitt berechnen.")
        print("0 ... Exit")

        wahl = input("Auswahl: ").strip()

        if wahl == "1":
            fach_hinzufuegen(faecher)
        elif wahl == "2":
            notendurchschnitt_ausgeben(faecher)
        elif wahl == "3":
            top_oder_flop_ausgeben(faecher, top=True)
        elif wahl == "4":
            top_oder_flop_ausgeben(faecher, top=False)
        elif wahl == "5":
            fach_suchen(faecher)
        elif wahl == "0":
            print("Bye!")
            break
        else:
            print("Ungültige Auswahl.\n")


if __name__ == "__main__":
    menu()