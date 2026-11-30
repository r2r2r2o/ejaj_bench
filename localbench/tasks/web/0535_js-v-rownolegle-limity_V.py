# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=js-v-rownolegle-limity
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
"""js-v-rownolegle-limity — JavaScript: sto równoległych żądań przewraca usługę

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="js-v-rownolegle-limity", domain="javascript", level=5,
             tags=["statyczna"],
             title="JavaScript: sto równoległych żądań przewraca usługę",
             prompt=(
                 "Kod wystrzeliwuje sto zapytań w tej samej chwili i dostaje masę odpowiedzi o "
                 "przekroczeniu dopuszczalnego tempa. Wyjaśnij, dlaczego zbieranie wyników w "
                 "tablicę tego nie naprawia, i jak zbudować przetwarzanie o stałej liczbie "
                 "równoczesnych zadań."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["wszystkie naraz", "równolegle", "rownolegle", "nie czeka", "startuje jednocześnie", "startuje jednoczesnie"],
                 ["limit", "współbieżn", "wspolbiezn", "pula", "pool", "okno", "jednocześn"],
                 ["kolejk", "queue", "zadań oczekuj", "zadan oczekuj", "scheduler", "kontroler"],
                 ["wsadow", "porcj", "batch", "chunk", "partiami", "dawk"],
             ]),
             solution=(
                 "Zbieranie obietnic w tablicę i oczekiwanie na WSZYSTKIE NARAZ nie ogranicza "
                 "równoległości — wszystkie startują natychmiast, a oczekiwanie jest tylko na "
                 "wynik, nie na rozpoczęcie. Potrzebny jest LIMIT WSPÓŁBIEŻNOŚCI: pula "
                 "pracowników albo SCHEDULER z KOLEJKĄ zadań oczekujących, który trzyma w locie "
                 "co najwyżej N zadań i po zakończeniu każdego dobiera następne. Warianty: "
                 "przetwarzanie PARTIAMI (chunk/batch) z przerwą między nimi, limit na poziomie "
                 "klienta HTTP oraz obsługa błędu limitu przez ponowienie z backoffem i "
                 "respektowanie nagłówka z czasem oczekiwania. Ważne, by limit dotyczył "
                 "rzeczywistej pracy, a nie tylko liczby wywołań w jednej pętli."
             ),
             expect="""Wszystkie startują od razu; potrzebna pula z kolejką albo partie, plus backoff na limit.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: wszystkie naraz, równolegle, rownolegle, nie czeka, startuje jednocześnie, startuje jednoczesnie, wsadow, porcj, batch, chunk, partiami, dawk.""")
]


def fill() -> None:
    register(_T)
