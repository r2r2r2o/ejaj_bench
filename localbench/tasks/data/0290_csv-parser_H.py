# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=csv-parser
# verifier_kind=exec
# execution_requirement=always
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
# leakage_shape=kod
# === TASK-SPEC-V3 END ===
"""csv-parser — CSV: wielolinijkowe pola w cudzysłowach

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import io

_T: list[Task] = [
    Task(
        key="csv-parser", domain="csv", level=4, lang="pl", tags=["edge"],
        title="CSV: wielolinijkowe pola w cudzysłowach",
        prompt=(
            "Napisz `parsuj_csv(tekst)`, które zamienia CAŁY tekst CSV na listę wierszy (lista list "
            "pól). Pole w cudzysłowie może zawierać przecinek ORAZ znak nowej linii — taki wiersz "
            "zajmuje kilka linii tekstu i musi zostać scalony w jeden rekord. Podwójny cudzysłów "
            "w polu zapisuje się jako dwa znaki.\n"
            "Zwróć tylko kod w ```python."
        ),
        max_tokens=900, kind="code",
        test_code="""\
def _test():
    q = chr(34)
    nl = chr(10)
    # drugi rekord rozciaga sie na dwie linie tekstu: pole 'z<NL>w"v' jest w cudzyslowach
    txt = 'a,b,c' + nl + q + 'x,y' + q + ',' + q + 'z' + nl + 'w' + q + q + 'v' + q
    wynik = parsuj_csv(txt)
    assert wynik == [['a', 'b', 'c'], ['x,y', 'z' + nl + 'w' + q + 'v']], wynik
    # Polecenie nie ustala, czy pusta linia to rekord.
    assert parsuj_csv('') in ([], [[]], [['']])
    assert parsuj_csv(nl) in ([], [[]], [['']])
    assert parsuj_csv(q + q) == [['']]
    assert parsuj_csv('a,b' + chr(13) + nl + 'c,d' + chr(13) + nl) == [['a', 'b'], ['c', 'd']]
    assert parsuj_csv(q + 'x' + chr(13) + nl + 'y' + q) == [['x' + chr(13) + nl + 'y']]
    assert parsuj_csv('a,,' + nl + ',b, c ' + nl) == [['a', '', ''], ['', 'b', ' c ']]
    assert parsuj_csv(q + nl + ',' + q + ',1' + nl + '2,' + q * 6) == [[nl + ',', '1'], ['2', q + q]]
    print('PASS')

_test()
""",
        solution="""\
def parsuj_csv(tekst):
    import csv
    import io
    return [wiersz for wiersz in csv.reader(io.StringIO(tekst, newline='')) if wiersz]
""",
        expect="""def parsuj_csv(tekst):
    import csv
    import io
    return [wiersz for wiersz in csv.reader(io.StringIO(tekst, newline='')) if wiersz]
""",
    )
]


def fill() -> None:
    register(_T)
