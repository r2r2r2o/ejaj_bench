# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=c-v-modulo-dla-ujemnych
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_natywny_dotnet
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
"""c-v-modulo-dla-ujemnych — C: modulo liczby ujemnej daje minus (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="c-v-modulo-dla-ujemnych", domain="c",
             level=5,
             title="C: modulo liczby ujemnej daje minus (V)",
             prompt=(
                 "Funkcja indeksuje tablicę haszową przez `hash % rozmiar` i przy ujemnym hashu "
                 "wychodzi ujemny indeks, co kończy się odczytem poza tablicą. Student twierdzi, "
                 "że „modulo zawsze daje resztę od 0 do rozmiar-1”. Sprawdź na liczbach i podaj "
                 "poprawkę."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["-3", "minus trzy"],
                 ["znak dzielnej", "znakiem dzielnej", "dzielna", "dzielnej"],
                 ["obcina", "obcina", "ku zeru", "w stronę zera", "w strone zera", "truncat"],
                 ["+ rozmiar", "+ rozmiar", "dodać rozmiar", "dodac rozmiar", "abs", "unsigned",
                  "& (rozmiar", "potęg", "poteg", "gdy ujemn", "jesli ujemn", "jeśli ujemn",
                  "tylko dla ujemn", "r < 0", "r<0", "warunkowo", "ujemny indeks"],
                 ["od −3 do 3", "od -3 do 3", "zakres", "poza tablic"],
             ]),
             solution=(
                 "W C (i w większości języków z dzieleniem całkowitym) wynik dzielenia OBCINA "
                 "się KU ZERU, a reszta ma ZNAK DZIELNEJ. Dla −7 % 4 wychodzi więc −3, a nie 3: "
                 "bo −7 = (−1)·4 + (−3). To nie „reszta od 0 do 3”, tylko od −3 do 3 — ujemny "
                 "indeks, który w C prowadzi do odczytu poza tablicą (a to niezdefiniowane "
                 "zachowanie, nie wyjątek). Poprawki (zakładamy rozmiar dodatni): "
                 "(1) `r = hash % rozmiar; if (r < 0) r += rozmiar;` — dodawać rozmiar TYLKO "
                 "GDY wynik jest UJEMNY; bezwarunkowe `((hash % rozmiar) + rozmiar) % rozmiar` "
                 "może PRZEPEŁNIĆ int, gdy rozmiar i reszta są bliskie INT_MAX; (2) rzutować "
                 "na typ BEZNAKOWY (`unsigned`) przed modulo, wtedy wynik jest zawsze "
                 "nieujemny; (3) przy "
                 "rozmiarze będącym POTĘGĄ DWÓJKI użyć maski `hash & (rozmiar - 1)` — szybciej "
                 "i bez problemu ze znakiem, ale tylko wtedy, gdy rozmiar jest potęgą dwójki. "
                 "Dodatkowo warto zadbać o rozmiar tablicy jako liczbę pierwszą (lepsze "
                 "rozproszenie). Wniosek: ZAKRES wyniku modulo zależy od języka — w Pythonie "
                 "wynik jest nieujemny (bo dzielenie zaokrągla w dół), w C/Java/C# ujemny. Kod "
                 "przenoszony między językami psuje się właśnie tutaj."
             ),
             expect="""−7 % 4 = −3 w C (znak dzielnej, obcinanie ku zeru); poprawka: dodać rozmiar tylko gdy r < 0 (bezwarunkowe podwójne modulo przepełnia int), unsigned lub maska przy potędze dwójki.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: od −3 do 3, od -3 do 3, zakres, poza tablic.""")
]


def fill() -> None:
    register(_T)
