# Passwort-Manager: Ein Tool zum Speichern von Zugangsdaten
# Fokus: Datensicherheit und Datei-Management

def menue_anzeigen():
    print("\n--- MEIN PASSWORT-MANAGER ---")
    print("1. Neues Passwort speichern")
    print("2. Gespeicherte Passwörter anzeigen")
    print("3. Programm beenden")

def passwort_speichern():
    seite = input("Für welche Webseite/App? ")
    nutzer = input("Benutzername: ")
    pw = input("Passwort: ")
    
    # Speichern im Format: Seite | Nutzer | PW
    eintrag = f"{seite} | {nutzer} | {pw}\n"
    
    with open("meine_passwoerter.txt", "a", encoding="utf-8") as datei:
        datei.write(eintrag)
    print("Erfolg: Daten wurden sicher in der Datei gespeichert!")

def passwort_anzeigen():
    print("\nIhre gespeicherten Zugangsdaten:")
    try:
        with open("meine_passwoerter.txt", "r", encoding="utf-8") as datei:
            daten = datei.readlines()
            if not daten:
                print("Keine Daten gefunden.")
            else:
                for zeile in daten:
                    print(zeile.strip())
    except FileNotFoundError:
        print("Es existiert noch keine Passwort-Datei.")

def main():
    while True:
        menue_anzeigen()
        auswahl = input("Wahl (1-3): ")
        
        if auswahl == '1':
            passwort_speichern()
        elif auswahl == '2':
            passwort_anzeigen()
        elif auswahl == '3':
            print("Programm beendet. Bleiben Sie sicher!")
            break
        else:
            print("Ungültige Eingabe.")

if __name__ == "__main__":
    main()