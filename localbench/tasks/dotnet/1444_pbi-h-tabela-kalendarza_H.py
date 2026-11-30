# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pbi-h-tabela-kalendarza
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=web_api_formaty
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
"""pbi-h-tabela-kalendarza — Power BI: funkcje czasu zwracają dziwne wyniki

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key="pbi-h-tabela-kalendarza", domain="powerbi", level=4,
             tags=["edge", "statyczna"],
             title="Power BI: funkcje czasu zwracają dziwne wyniki",
             prompt=(
                 "Funkcje okresów działają niekonsekwentnie: raz liczą poprawnie, raz zwracają "
                 "puste albo zawyżone wartości. Wyjaśnij, jakiego elementu brakuje w modelu."
             ),
             max_tokens=600,
             # F0523: oznaczenie wymagane w KLASYCZNYM time intelligence
             # (tryby kalendarzowe rządzą się inaczej); powtórzone daty
             # unieważniają klucz tabeli dat.
             evaluator=reject_specific_claim(must_have([
                 ["kalendarz", "tabela dat", "wymiar czas", "ciągł", "ciagl", "bez luk"],
                 ["klasyczn", "classic", "tryb", "mode", "oznaczon", "mark"],
                 ["rok", "miesiąc", "miesiac", "kwartał", "kwartal", "dzień", "dzien", "kolumn"],
                 ["duplikat", "powtórzon", "powtorzon", "unikaln", "luka", "brak dat", "zakres",
                  "unieważnia", "uniewaznia", "klucz"],
                 ["relacj", "związan", "zwiazan", "powiązan", "powiazan", "fakt"],
             ]), ["zawsze wymaga oznaczenia", "zawsze trzeba oznaczyc",
                   "wiersze mnozone", "mnozenie wierszy", "wynik bywa zawyzony"]),
             solution=(
                 "Funkcje okresów wymagają TABELI DAT (wymiaru czasu), CIĄGŁEJ i bez LUK, z "
                 "kolumnami ROK, MIESIĄC, KWARTAŁ, DZIEŃ, i powiązanej RELACJĄ z tabelami "
                 "faktów po dacie. W KLASYCZNYM time intelligence tabelę trzeba OZNACZYĆ jako "
                 "tabelę dat — bez oznaczenia silnik nie wie, po czym nawigować; tryby "
                 "kalendarzowe mają własne zasady. Przy LUKACH okresy liczą się niepoprawnie; "
                 "POWTÓRZONE wartości UNIEWAŻNIAJĄ klucz tabeli dat (to błąd klucza, nie "
                 "reguła duplikacji). Tabelę dat buduje się raz i podłącza do "
                 "wszystkich faktów, także tych bez transakcji w danym dniu — stąd wymóg "
                 "CIĄGŁOŚCI."
             ),
             expect="""Potrzebna ciągła tabela dat oznaczona jako data, bez luk i duplikatów, powiązana z faktami.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: rok, miesiąc, miesiac, kwartał, kwartal, dzień, dzien, kolumn.""")
]


def fill() -> None:
    register(_T)
