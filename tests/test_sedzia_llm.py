"""Sędzia LLM tylko wskazuje rozbieżności: nie zna oceny, nie zmienia jej i nie ocenia sam siebie."""
import json
from types import SimpleNamespace

import pytest

from tools import sedzia_llm as s


@pytest.mark.parametrize("tekst, koniec, poprawna", [
    ('{"bledy": [], "poprawna": true}', "stop", True),
    ('```json\n{"bledy": ["zła liczba"], "poprawna": false}\n```', "stop", False),
    ('{"bledy": ["lista błędów bez pola poprawna"]}', "stop", False),
    ('{"bledy": ["słowo "zły" w cudzysłowie"], "poprawna": false}', "stop", False),
    ('{"bledy": ["słowo "zły" w cudzysłowie"]}', "stop", None),
    ('{"bledy": []}', "stop", None),
    ('{"bledy": [], "poprawna": "tak"}', "stop", None),
    ('{"bledy": [], "poprawna": true}', "length", None),
    ("Odpowiedź jest dobra.", "stop", None),
    ("", "stop", None),
])
def test_odczytaj(tekst, koniec, poprawna):
    assert s.odczytaj(tekst, koniec)["poprawna"] is poprawna


@pytest.mark.parametrize("ocena, poprawna, oczekiwane", [
    (1.0, True, "zgodne"), (0.5, False, "zgodne"), (1.0, False, "grader_przepuscil"),
    (0.5, True, "grader_za_surowy"), (1.0, None, "bez_werdyktu"), (None, True, "bez_oceny"),
])
def test_rodzaj(ocena, poprawna, oczekiwane):
    assert s.rodzaj(ocena, poprawna) == oczekiwane


def _zadanie(kind="text"):
    return SimpleNamespace(kind=kind, prompt="Ile to 2+2?", solution="4", expect=None)


def _wpis(klucz, odpowiedz, **pola):
    return {"key": klucz, "answer": odpowiedz, "score": 0.123, **pola}


def test_osadz_nie_zmienia_ocen_i_wznawia(monkeypatch):
    monkeypatch.setattr(s, "_evaluate", lambda _z, odpowiedz: (float("4" in odpowiedz), "opis gradera"))
    zadania = {"a": _zadanie(), "b": _zadanie(), "kod": _zadanie("code"), "uciete": _zadanie(), "limit": _zadanie()}
    wpisy = [_wpis("a", "4, bo 2+2=5"), _wpis("b", "cztery"), _wpis("kod", "print(4)"),
             _wpis("uciete", "4", answer_truncated=True), _wpis("limit", "4", finish_reason="length"),
             _wpis("obce", "4")]
    kopia, pytania = json.dumps(wpisy), []

    def pytaj(tresc):
        pytania.append(tresc)
        dobra = "cztery" in tresc[1]["content"]
        return {"poprawna": dobra, "bledy": [] if dobra else ["2+2 to nie 5"]}

    werdykty, pominiete = s.osadz(wpisy, zadania, pytaj, {})
    assert {k: w["rodzaj"] for k, w in werdykty.items()} == {"a": "grader_przepuscil", "b": "grader_za_surowy"}
    assert pominiete == ["uciete", "limit", "obce"]
    assert json.dumps(wpisy) == kopia
    assert "0.123" not in str(pytania) and "opis gradera" not in str(pytania)

    s.osadz(wpisy, zadania, pytaj, werdykty)
    assert len(pytania) == 2
    s.osadz([_wpis("a", "nowa odpowiedź 4")], zadania, pytaj, werdykty)
    assert len(pytania) == 3

    tekst = s.raport(werdykty, pominiete, {w["key"]: w["answer"] for w in wpisy}, "sędzia", "zawodnik")
    assert "zgodne z graderem: 0" in tekst and "sędzia: 2+2 to nie 5" in tekst and "uciete, limit, obce" in tekst


def test_raport_nie_rozbija_ogrodzenia():
    werdykty = {"a": {"poprawna": False, "bledy": ["x"], "ocena": 1.0, "opis": "", "rodzaj": "grader_przepuscil"}}
    assert "\n`````text\n````\nkod\n````\n`````\n" in s.raport(werdykty, [], {"a": "````\nkod\n````"}, "s", "z")


def test_model_nie_ocenia_wlasnych_odpowiedzi(tmp_path, monkeypatch, capsys):
    modele = tmp_path / "m.yaml"
    modele.write_text("models:\n  - name: alias\n    model_id: ten-sam\n", encoding="utf-8")
    wynik = tmp_path / "bench.json"
    wynik.write_text(json.dumps({"models": [{"name": "ten-sam", "quality": {"tasks": []}}]}), encoding="utf-8")
    monkeypatch.setattr(s, "zapytaj", lambda *_: pytest.fail("nie wolno pytać"))
    assert s.main([str(wynik), "--models-file", str(modele), "--sedzia", "alias"]) == 2
    assert "własnych odpowiedzi" in capsys.readouterr().err


def test_main_zapisuje_raport_obok_wyniku(tmp_path, monkeypatch):
    klucz = next(t.key for t in s.TASKS if t.kind == "text")
    modele = tmp_path / "m.yaml"
    modele.write_text("models:\n  - name: qwen/x\n", encoding="utf-8")
    wynik = tmp_path / "bench.json"
    tresc = json.dumps({"models": [{"name": "inny", "quality": {"tasks": [_wpis(klucz, "nie wiem")]}}]})
    wynik.write_text(tresc, encoding="utf-8")
    monkeypatch.setattr(s, "zapytaj", lambda *_: {"poprawna": False, "bledy": ["brak odpowiedzi"]})
    assert s.main([str(wynik), "--models-file", str(modele), "--sedzia", "qwen/x"]) == 0
    assert wynik.read_text(encoding="utf-8") == tresc
    assert json.loads((tmp_path / "sedzia-qwen_x.json").read_text(encoding="utf-8"))[klucz]["poprawna"] is False
    assert (tmp_path / "sedzia-qwen_x.md").exists()
