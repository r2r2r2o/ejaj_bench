# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=algorytmika-h-pamiec-rekurencji
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=matematyka_statystyka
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
"""algorytmika-h-pamiec-rekurencji — Algorytmika: rekurencja O(log n) zjada pamięć (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key="algorytmika-h-pamiec-rekurencji", domain="algorytmika",
             level=4, tags=["edge"],
             title="Algorytmika: rekurencja O(log n) zjada pamięć (H)",
             prompt=(
                 "Funkcja rekurencyjna dzieli zakres na pół i wywołuje się dwa razy. Czas pracy "
                 "rośnie jak O(n), ale przy n = 1 000 000 program kończy się przepełnieniem "
                 "stosu, a wersja iteracyjna o tym samym czasie działa. Wyjaśnij, gdzie znika "
                 "pamięć, i podaj dwie poprawki."
             ),
             max_tokens=900,
             evaluator=reject_specific_claim(must_have([
                 ["stos", "stack"],
                 ["głębokoś", "glebokos", "głębok", "glebok", "poziom"],
                 ["ramk", "stack frame"],
                 ["logarytmiczn", "o(log n)", "log n", "log₂", "log2"],
                 ["iteracyjn", "iteracj", "jawnym stosem", "bufor", "lokaln"],
             ]), [
                 r"glebokosc[^.!?\n]{0,35}(?:rosnie|jest|wynosi)[^.!?\n]{0,20}liniow",
                 r"milion(?:a|ow)?\s+(?:zywych\s+)?(?:poziomow|ramek)",
             ]),
             solution=(
                 "Przy rzeczywistym podziale obu zakresów na pół głębokość stosu jest "
                 "logarytmiczna, także gdy ramki rodziców zachowują wyniki pierwszej gałęzi. "
                 "Dla miliona elementów to około 21 poziomów, nie milion. Przepełnienie "
                 "mogą wyjaśniać duże lokalne bufory lub inna rzeczywista rekurencja; "
                 "bez kodu i rozmiaru ramek nie można wskazać jednej przyczyny. Należy "
                 "sprawdzić implementację. Poprawki: przenieść lub zmniejszyć duże dane "
                 "lokalne oraz zastąpić rekurencję iteracją z jawnym stosem."
             ),
             expect="""Przy dzieleniu na pół głębokość to O(log n), także bez TCO; sprawdzić rozmiar ramek i kod. Możliwe poprawki: mniejsze bufory oraz iteracja z jawnym stosem.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: ramk, stack frame.""")
]


def fill() -> None:
    register(_T)
