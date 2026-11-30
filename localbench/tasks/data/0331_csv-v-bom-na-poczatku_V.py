# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=csv-v-bom-na-poczatku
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""csv-v-bom-na-poczatku — CSV: pierwsza kolumna nie znajduje nagłówka (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='csv-v-bom-na-poczatku', domain='csv',
             level=5,
             tags=[],
             title='CSV: pierwsza kolumna nie znajduje nagłówka (V)',
             prompt='Plik CSV wczytany w programie ma nagłówek pozornie poprawny, ale odwołanie do pierwszej kolumny nie działa. Podgląd w edytorze wygląda dobrze. Co jest w pliku i jak to sprawdzić?',
             max_tokens=950,
             evaluator=must_have([
                 ['bom', 'byte order mark', 'feff', 'znacznik kolejnoś', 'znacznik kolejnos'],
                 ['niewidocz', 'ukryt', 'na początk', 'pierwsz'],
                 ['kodowani', 'utf-8', 'utf8', 'cp1250', 'windows-1250'],
                 ['strip', 'usuń', 'usun', 'obetnij', 'utf-8-sig'],
                 ['utf-8-sig', 'obciąć', 'obciac', 'hexdump', 'początkowe bajty', 'poczatkowe bajty'],
             ]),
             solution='Plik zaczyna się od BOM (Byte Order Mark, bajty EF BB BF) — znacznika kodowania UTF-8 wstawionego przez arkusz kalkulacyjny. Jest NIEWIDOCZNY w podglądzie, ale staje się pierwszym znakiem nazwy PIERWSZEJ kolumny, więc nazwa „id” w kodzie nie pasuje do „\\ufeffid”. Objaw: działa wszystko poza pierwszą kolumną, a czasem pierwsza wartość ma dziwny znak. Sprawdzenie: podejrzeć początkowe bajty pliku (hexdump) albo porównać długość nazwy z oczekiwaną. Naprawa po stronie czytnika: otwierać z kodowaniem utf-8-sig, które USUWA znacznik, albo obciąć go jawnie ze pierwszej nazwy. Po stronie zapisu: nie dodawać BOM, jeśli odbiorca go nie oczekuje.',
             expect="""Plik zaczyna się od BOM (Byte Order Mark, bajty EF BB BF) — znacznika kodowania UTF-8 wstawionego przez arkusz kalkulacyjny.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: niewidocz, ukryt, na początk, pierwsz, strip, usuń, usun, obetnij, utf-8-sig, utf-8-sig, obciąć, obciac, hexdump, początkowe bajty, poczatkowe bajty.""")
]


def fill() -> None:
    register(_T)
