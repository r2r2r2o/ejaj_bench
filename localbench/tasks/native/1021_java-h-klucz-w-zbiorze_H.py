# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=java-h-klucz-w-zbiorze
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""java-h-klucz-w-zbiorze — Java: obiekt ginie w zbiorze po zmianie pola

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="java-h-klucz-w-zbiorze", domain="java", level=4,
             tags=["edge"],
             title="Java: obiekt ginie w zbiorze po zmianie pola",
             prompt=(
                 "Obiekt wrzucony do zbioru opartego na skrócie przestaje być w nim znajdowany "
                 "po zmianie jednego z pól. Wyjaśnij, dlaczego tak się dzieje, i jak zbudować "
                 "typ, który jest bezpieczny jako element takiego zbioru."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["skrót", "skrot", "hash", "kubełek", "kubelek", "koszyk"],
                 ["zmian", "niemutowaln", "niezmien", "final", "modyfikow"],
                 ["equals", "równoś", "rownos", "porównan", "porownan"],
                 ["inny kubełek", "inny kubelek", "nie znajdz", "nie trafia", "znikną", "znikna"],
             ]),
             solution=(
                 "Zbiór najpierw liczy SKRÓT, żeby wybrać KUBEŁEK, a dopiero tam porównuje "
                 "przez EQUALS. Skrót zależy od wartości pól, więc po ZMIANIE pola obiekt "
                 "szuka się w INNYM KUBEŁKU niż ten, w którym leży — więc obiekt NIE ZOSTAJE "
                 "ZNALEZIONY (NIE TRAFIA do wyniku), choć wciąż jest w kolekcji. Zasada: klucz musi być "
                 "NIEMUTOWALNY — pola składowe finalne i niezmienne, a typ bez setterów. Jeśli "
                 "mutacja jest konieczna, trzeba najpierw usunąć obiekt, zmienić i wstawić "
                 "ponownie."
             ),
             expect="""Skrót zależy od pola; po zmianie inny kubełek, więc brak trafienia. Klucz niemutowalny.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: equals, równoś, rownos, porównan, porownan.""")
]


def fill() -> None:
    register(_T)
