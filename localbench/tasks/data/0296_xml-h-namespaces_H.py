# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=xml-h-namespaces
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_python_dane
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""xml-h-namespaces — XML: przestrzenie nazw (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

def _xml_ns_eval(baza) -> "callable":
    """Bramka FAŁSZYWEGO POZYTYWU dla `xml-h-namespaces`.

    ZADANIE pyta „CZY a:t i b:t są w tej samej przestrzeni nazw?". Grupa z synonimem
    „tej samej przestrzeni" (przepisanym z pytania) trafiała także w PRZECZENIE:
    „nie znajdują się w tej samej przestrzeni nazw" dostawało punkt (detektory B4/B5).
    „ta sama przestrzeń" bez „nie" nie da się odróżnić samym wzorcem, bo `trafienie()`
    jest dopasowaniem podciągu — więc pytanie o sens rozstrzyga osobna bramka.

    Uzasadnienie, dlaczego to nie jest „kara za słowo »nie«": negacja jest tu
    odpowiedzią na CAŁE pytanie, a nie jednym fragmentem. Odpowiedź poprawna
    („tak, oba w `urn:x`, prefiks to alias — URI decyduje") nie potrzebuje
    przeczenia przy orzeczeniu tożsamości.
    """
    from localbench.static_eval import _norm

    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        body = _norm(text or "")
        sprzeczne = [
            "nie sa w tej samej", "nie znajduja sie w tej samej",
            "nie naleza do tej samej", "sa w roznych przestrzeniach",
            "sa w innych przestrzeniach", "rozne przestrzenie nazw",
        ]
        if any(s in body for s in sprzeczne):
            return 0.0, "odpowiedź twierdzi, że NIE są w tej samej przestrzeni (błędna)"
        return baza(text, _r)

    # Opakowanie MUSI przepisać `requires`: inwentaryzacja trudności
    # (`test_etap28_liczba_grup_rosnie_z_poziomem`) czyta listę grup
    # z ewaluatora, żeby sprawdzić, że H/V/U różnią się liczbą wymagań.
    _ev.requires = getattr(baza, "requires", None)  # type: ignore[attr-defined]
    return _ev

_T: list[Task] = [
    Task(key="xml-h-namespaces", domain="xml", level=4, tags=["edge", "statyczna"],
             title="XML: przestrzenie nazw (hard)",
             prompt=(
                 "Dokument ma `<root xmlns:a=\"urn:x\" xmlns:b=\"urn:x\"><a:t/><b:t/></root>`. "
                 "Czy elementy `a:t` i `b:t` są w tej samej przestrzeni nazw? "
                 "Uzasadnij i wyjaśnij rolę prefiksu."
             ),
             max_tokens=500,
             evaluator=_xml_ns_eval(must_have([
                 # B.2r (domknięcie B.5): grupa była synonimem PRZEPISANYM Z PYTAŃIA
                 # („tej samej przestrzeni") i trafiała w PRZECZENIU — odpowiedź
                 # „nie znajdują się w tej samej przestrzeni nazw" dostawała punkt
                 # (detektory B4 i B5). Teraz punkt daje TWIERDZENIE, że są w tej
                 # samej przestrzeni; zaprzeczenie celowo nie ma wariantu.
                 ["sa w tej samej przestrzeni", "sa w tej samej", "naleza do tej samej",
                  "tej samej przestrzeni nazw", "oba w przestrzeni urn:x",
                  "w tej samej przestrzeni nazw", "sa w przestrzeni nazw",
                  "naleza do przestrzeni nazw", "oba sa w przestrzeni",
                  "tak, oba", "tak - oba"],
                 # …ale sama deklaracja to za mało: musi być powód (URI, nie prefiks).
                 ["decyduje uri", "uri decyduje", "identyfikator decyduje", "nie prefiks",
                  "uri jest", "uri to", "identyfikuje przestrzen", "tozsamosci elementu"],
                 # Prefiks to ALIAS — inaczej niż w odpowiedzi 045256 („mają różne
                 # prefiksy, więc są w różnych przestrzeniach"), która jest błędna.
                 ["alias", "nazwa lokalna", "tylko skrót", "tylko skrot", "tylko etykiet"],
                 ["nie ma znaczenia dla tożsamości", "nieistotn", "dowolna nazwa",
                  "dowolny prefiks", "nazwa prefiksu nie"],
             ])),
             solution=(
                 'TAK — oba są w przestrzeni nazw `urn:x`, bo to URI decyduje o '
                 'przynależności, a nie prefiks. `a` i `b` to tylko aliasy; ten sam URI '
                 'pod dwiema nazwami. Prefiks jest lokalnym skrótem, jego nazwa nie ma '
                 'znaczenia dla tożsamości elementu.'
             ),
             expect="""Tak — decyduje URI, prefiks to tylko alias.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: sa w tej samej przestrzeni, sa w tej samej, naleza do tej samej, tej samej przestrzeni nazw, oba w przestrzeni urn:x, w tej samej przestrzeni nazw, sa w przestrzeni nazw, naleza do przestrzeni nazw, oba sa w przestrzeni, tak, oba, tak - oba, nie ma znaczenia dla tożsamości, nieistot.""")
]


def fill() -> None:
    register(_T)
