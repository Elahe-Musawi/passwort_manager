# 🔐 Passwort-Manager

Ein kleiner Kommandozeilen-Passwort-Manager in Python. Dieses Projekt hilft mir, das Konzept der Datensicherheit praktisch anzuwenden.

## Sicherheitskonzept
- **Master-Passwort:** Wird nie gespeichert. Daraus wird mit **PBKDF2-HMAC-SHA256** (600.000 Iterationen) und einem zufälligen **Salt** ein Schlüssel abgeleitet.
- **Verschlüsselung:** Der gesamte Tresor (`tresor.bin`) wird mit **Fernet** (AES-128-CBC + HMAC-SHA256) verschlüsselt. Ohne Master-Passwort sind die Daten nicht lesbar.
- **Integrität:** Ein falsches Master-Passwort oder eine manipulierte Datei wird erkannt (HMAC).
- **Eingabe:** Passwörter werden mit `getpass` verdeckt eingegeben.

## Installation & Start
```bash
pip install -r requirements.txt
python passwort_manager.py
```

## Tests
```bash
pip install pytest
pytest
```

## Mögliche Erweiterungen
- Passwort-Generator
- Einträge suchen, bearbeiten und löschen
- Passwort in die Zwischenablage kopieren statt anzeigen
