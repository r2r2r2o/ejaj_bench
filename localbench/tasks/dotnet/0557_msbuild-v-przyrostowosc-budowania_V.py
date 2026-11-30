# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=msbuild-v-przyrostowosc-budowania
# verifier_kind=consistency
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""msbuild-v-przyrostowosc-budowania — MSBuild: budowanie przebudowuje wszystko przy każdej zmianie

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="msbuild-v-przyrostowosc-budowania", domain="msbuild", level=5,
             tags=["statyczna"],
             title="MSBuild: budowanie przebudowuje wszystko przy każdej zmianie",
             prompt=(
                 "Nawet drobna zmiana powoduje pełną przebudowę wszystkich projektów. Wyjaśnij, "
                 "na jakiej podstawie system decyduje o pominięciu kroku, i co psuje tę "
                 "decyzję."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["wejści", "wejsci", "wyjści", "wyjsci", "znacznik", "czas", "nowsz", "starsz"],
                 ["pomini", "pomin", "przyrost", "inkrementaln", "pominąć", "pominac", "pominąc"],
                 ["znacznik czasu", "znacznik", "czas modyfikacj", "data", "etykiet", "regenerowan"],
                 ["cel", "zadanie", "generuje", "nadpisuj", "zawsze nowy", "kopiuj", "nieaktualn"],
             ]),
             solution=(
                 "Decyzja opiera się na porównaniu WEJŚĆ i WYJŚĆ: jeśli każde wyjście jest "
                 "NOWSZE niż wszystkie wejścia, krok jest POMIJANY (przyrostowość). Pełna "
                 "przebudowa bierze się stąd, że któryś WYJŚCIE jest odświeżane za każdym "
                 "razem — np. GENEROWANY plik z nowym ZNACZNIKIEM CZASU, kopiowanie nadpisujące "
                 "wynik, albo cel bez zadeklarowanych wejść, więc uznawany za zawsze "
                 "NIEAKTUALNY. Do tego dochodzi: nadpisywanie tego samego pliku przez dwa cele, "
                 "zmiana czasu systemowego i katalogi pośrednie kasowane przez inne narzędzie. "
                 "Naprawa: dokładnie zadeklarować wejścia i wyjścia, nie ruszać plików bez "
                 "zmiany treści, unikać generowania „na wszelki wypadek” i rozdzielić katalogi "
                 "pośrednie per projekt."
             ),
             expect="Porównanie znaczników czasu wejść i wyjść; wyjście odświeżane co krok albo brak deklaracji wejść.")
]


def fill() -> None:
    register(_T)
