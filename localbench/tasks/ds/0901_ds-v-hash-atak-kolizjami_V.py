# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ds-v-hash-atak-kolizjami
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=algorytmy_struktury_krypto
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
"""ds-v-hash-atak-kolizjami — Struktury: tablica mieszająca nagle zwalnia przy jednym żądaniu

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ds-v-hash-atak-kolizjami", domain="struktury_danych", level=5,
             tags=["statyczna"],
             title="Struktury: tablica mieszająca nagle zwalnia przy jednym żądaniu",
             prompt=(
                 "Serwer obsługuje ruch normalnie, ale po przyjęciu danych od jednego klienta "
                 "czas odpowiedzi rośnie skokowo, a procesor pracuje bez przerwy. Wyjaśnij "
                 "mechanizm i sposoby obrony."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["kolizj", "kolizyj", "zderzen", "tej samej pozycj", "jedn pozycj", "jedną pozycj", "jedna pozycj"],
                 ["przewidywaln", "przewidyw", "odgadn", "dobran", "wiedząc", "wiedzac", "znając funkcj", "znajac funkcj"],
                 ["mieszaj", "funkcj", "hash", "ziarno", "sól", "sol", "losow"],
                 ["drzewo", "drzewa", "zrównoważon", "zrownowazon", "lista", "liniow"],
                 ["limit", "ogranicz", "rozmiar", "wejści", "wejsci", "walidacj", "guard"],
             ]),
             solution=(
                 "To atak KOLIZJAMI: jeśli funkcja MIESZAJĄCA jest PRZEWIDYWALNA, napastnik może "
                 "DOBRAĆ klucze tak, że wszystkie trafią do jednej POZYCJI. Wtedy wyszukiwanie "
                 "przestaje być stałe i staje się LINIOWE (przeglądanie LISTY), a koszt rośnie "
                 "kwadratowo przy wielu kluczach — procesor pracuje, choć ruch wygląda zwykle. "
                 "Obrona: LOSOWE ZIARNO/SÓL w funkcji (nie da się odgadnąć rozkładu), DRZEWO "
                 "zamiast listy w kubełku (koszt logarytmiczny przy kolizjach), OGRANICZENIE "
                 "ROZMIARU wejścia i liczby kluczy z jednego źródła, WALIDACJA i LIMIT na "
                 "poziomie API. Wniosek: bezpieczeństwo struktury zależy od jakości funkcji "
                 "mieszającej i od tego, czy napastnik może przewidzieć jej wynik."
             ),
             expect="Atak kolizjami przy przewidywalnej funkcji; losowe ziarno, drzewo w kubełku, limity wejścia.")
]


def fill() -> None:
    register(_T)
