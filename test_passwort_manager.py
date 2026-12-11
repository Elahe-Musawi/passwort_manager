import pytest
from cryptography.fernet import Fernet, InvalidToken

import passwort_manager as pm


@pytest.fixture(autouse=True)
def im_tmp_ordner(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)


def _fernet(master: str) -> Fernet:
    return Fernet(pm.schluessel_ableiten(master, pm.salt_laden_oder_erzeugen()))


def test_tresor_ist_verschluesselt():
    f = _fernet("geheim123")
    pm.tresor_speichern(f, [{"seite": "github", "nutzer": "elahe", "passwort": "SuperGeheim!"}])
    with open(pm.TRESOR_DATEI, "rb") as datei:
        roh = datei.read()
    assert b"SuperGeheim!" not in roh
    assert b"github" not in roh


def test_richtiges_master_passwort_entschluesselt():
    eintraege = [{"seite": "a", "nutzer": "b", "passwort": "c"}]
    pm.tresor_speichern(_fernet("geheim123"), eintraege)
    assert pm.tresor_laden(_fernet("geheim123")) == eintraege


def test_falsches_master_passwort_scheitert():
    pm.tresor_speichern(_fernet("geheim123"), [{"seite": "a", "nutzer": "b", "passwort": "c"}])
    with pytest.raises(InvalidToken):
        pm.tresor_laden(_fernet("falsch"))


def test_salt_wird_wiederverwendet():
    assert pm.salt_laden_oder_erzeugen() == pm.salt_laden_oder_erzeugen()
