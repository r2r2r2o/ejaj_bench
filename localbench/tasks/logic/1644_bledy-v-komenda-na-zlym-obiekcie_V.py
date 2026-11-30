# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=bledy-v-komenda-na-zlym-obiekcie
# verifier_kind=abstention
# execution_requirement=none
# capability_group=logika_rozumowanie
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
"""bledy-v-komenda-na-zlym-obiekcie — Błędy: komenda „naprawcza” naprawiła coś innego (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="bledy-v-komenda-na-zlym-obiekcie", domain="bledy",
             level=5,
             title="Błędy: komenda „naprawcza” naprawiła coś innego (V)",
             prompt=(
                 "Po awarii zespół uruchomił skrypt naprawczy. Alerty ustały, a problem pozostał "
                 "— teraz widać go tylko w danych. Skrypt nie zgłosił błędu i wypisał „OK: 1 "
                 "rekord zaktualizowany”. Jakie dwie rzeczy poszły nie tak i jak należało to "
                 "wykonać?"
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["rekord", "obiekt", "cel", "warunek", "where", "kryteri"],
                 ["alert", "monitor", "dane"],
                 ["dry-run", "dry run", "podgląd", "podglad", "bez zapisu"],
                 ["kopia", "kopię", "kopie", "kopi", "backup", "snapshot", "zrzut", "odwracaln"],
                 ["weryfikacj", "sprawdz", "sprawdź", "potwierdz", "potwierdź"],
             ]),
             solution=(
                 "Z komunikatu nie wynika, czy jeden rekord był właściwym celem. "
                 "Możliwy jest zły WARUNEK lub właściwy rekord ze zmianą, która "
                 "usunęła ALERT, ale nie naprawiła danych. To hipotezy, nie fakty. "
                 "Przed zmianą należy sprawdzić kryterium, cel i oczekiwaną liczbę rekordów, "
                 "wykonać DRY-RUN i przygotować KOPIĘ; po zmianie potrzebna jest "
                 "WERYFIKACJA danych i pierwotnego problemu niezależnie od alertów."
             ),
             expect="""Jednego rekordu nie można uznać za błąd bez oczekiwanego zakresu; sprawdzić cel, dry-run, kopię i efekt w danych.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: alert, monitor, dane.""")
]


def fill() -> None:
    register(_T)
