# Passwort-Manager: Ein Tool zum sicheren Speichern von Zugangsdaten
# Fokus: Datensicherheit und Datei-Management
#
# Sicherheitskonzept:
# - Aus einem Master-Passwort wird mit PBKDF2-HMAC-SHA256 (600.000 Iterationen)
#   und einem zufälligen Salt ein Schlüssel abgeleitet.
# - Der Tresor wird mit Fernet (AES-128-CBC + HMAC-SHA256) verschlüsselt.
# - Das Master-Passwort selbst wird nirgends gespeichert.
# - Passwörter werden bei der Eingabe nicht angezeigt (getpass).

import base64
import json
import os
from getpass import getpass

from cryptography.fernet import Fernet, InvalidToken
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

TRESOR_DATEI = "tresor.bin"
SALT_DATEI = "tresor.salt"
ITERATIONEN = 600_000


def schluessel_ableiten(master_passwort: str, salt: bytes) -> bytes:
    """Leitet aus dem Master-Passwort einen Fernet-Schlüssel ab."""
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt, iterations=ITERATIONEN)
    return base64.urlsafe_b64encode(kdf.derive(master_passwort.encode("utf-8")))


def salt_laden_oder_erzeugen() -> bytes:
    if os.path.exists(SALT_DATEI):
        with open(SALT_DATEI, "rb") as datei:
            return datei.read()
    salt = os.urandom(16)
    with open(SALT_DATEI, "wb") as datei:
        datei.write(salt)
    return salt


def tresor_laden(fernet: Fernet) -> list[dict]:
    """Entschlüsselt den Tresor. Wirft InvalidToken bei falschem Master-Passwort."""
    if not os.path.exists(TRESOR_DATEI):
        return []
    with open(TRESOR_DATEI, "rb") as datei:
        return json.loads(fernet.decrypt(datei.read()))


def tresor_speichern(fernet: Fernet, eintraege: list[dict]) -> None:
    daten = fernet.encrypt(json.dumps(eintraege).encode("utf-8"))
    with open(TRESOR_DATEI, "wb") as datei:
        datei.write(daten)


def menue_anzeigen():
    print("\n--- MEIN PASSWORT-MANAGER ---")
    print("1. Neues Passwort speichern")
    print("2. Gespeicherte Passwörter anzeigen")
    print("3. Programm beenden")


def passwort_speichern(fernet: Fernet, eintraege: list[dict]):
    seite = input("Für welche Webseite/App? ")
    nutzer = input("Benutzername: ")
    pw = getpass("Passwort (wird nicht angezeigt): ")

    eintraege.append({"seite": seite, "nutzer": nutzer, "passwort": pw})
    tresor_speichern(fernet, eintraege)
    print("Erfolg: Daten wurden verschlüsselt gespeichert!")


def passwort_anzeigen(eintraege: list[dict]):
    print("\nIhre gespeicherten Zugangsdaten:")
    if not eintraege:
        print("Keine Daten gefunden.")
        return
    for e in eintraege:
        print(f"{e['seite']} | {e['nutzer']} | {e['passwort']}")


def anmelden() -> tuple[Fernet, list[dict]] | None:
    neu = not os.path.exists(TRESOR_DATEI)
    if neu:
        print("Neuer Tresor wird angelegt.")
        master = getpass("Master-Passwort festlegen: ")
        if master != getpass("Master-Passwort wiederholen: "):
            print("Die Passwörter stimmen nicht überein.")
            return None
        if len(master) < 8:
            print("Das Master-Passwort muss mindestens 8 Zeichen lang sein.")
            return None
    else:
        master = getpass("Master-Passwort: ")

    fernet = Fernet(schluessel_ableiten(master, salt_laden_oder_erzeugen()))
    try:
        eintraege = tresor_laden(fernet)
    except InvalidToken:
        print("Falsches Master-Passwort.")
        return None
    if neu:
        tresor_speichern(fernet, eintraege)
    return fernet, eintraege


def main():
    sitzung = anmelden()
    if sitzung is None:
        return
    fernet, eintraege = sitzung

    while True:
        menue_anzeigen()
        auswahl = input("Wahl (1-3): ")

        if auswahl == '1':
            passwort_speichern(fernet, eintraege)
        elif auswahl == '2':
            passwort_anzeigen(eintraege)
        elif auswahl == '3':
            print("Programm beendet. Bleiben Sie sicher!")
            break
        else:
            print("Ungültige Eingabe.")


if __name__ == "__main__":
    main()
