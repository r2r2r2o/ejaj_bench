# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=algorytmika-h-dwa-stosy-kolejka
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""algorytmika-h-dwa-stosy-kolejka — Algorytmika: kolejka z dwóch stosów (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="algorytmika-h-dwa-stosy-kolejka", domain="algorytmika", level=4,
             tags=["edge"],
             title="Algorytmika: kolejka z dwóch stosów (H)",
             prompt=(
                 "Masz dwa stosy i żadnej innej struktury. Zaprojektuj kolejkę FIFO tak, żeby "
                 "operacje były zamortyzowanie tanie. Wyjaśnij, dlaczego pojedyncza operacja "
                 "może być kosztowna, a średni koszt i tak jest stały."
             ),
             max_tokens=800,
             evaluator=must_have([
                 # prompt mówi „dwa stosy" i „zamortyzowanie" — punkt musi wymagać
                 # OPISU MECHANIZMU (przerzucanie, warunek pustego stosu, O(1)),
                 # a nie powtórzenia nazw z treści zadania
                 ["przerzuc", "przelew", "przenosz", "przenies", "odwracaj", "odwrócenie kolejno",
                  "odwrocenie kolejno"],
                 ["gdy pusty", "jest pusty", "pusty stos", "tylko wtedy", "dopiero gdy"],
                 ["o(1)", "stały koszt", "staly koszt", "stała", "stala", "raz w życiu", "raz w zyciu",
                  "jednokrotn"],
                 ["każdy element", "kazdy element", "łącznie o(n)", "lacznie o(n)", "n operacji",
                  "sumaryczn"],
             ]),
             solution=(
                 "Dwa STOSY: `wejściowy` i `wyjściowy`. Dodawanie (enqueue) odkłada element na "
                 "STOS wejściowy. Pobieranie (dequeue): jeśli STOS wyjściowy jest pusty, "
                 "PRZERZUCAMY na niego całą zawartość wejściowego — odwracając kolejność — i "
                 "zdejmujemy z wierzchu. Pojedyncze pobranie może być kosztowne (O(n), gdy "
                 "przerzucamy n elementów), ale każdy element jest przerzucany RAZ w swoim życiu, "
                 "więc koszt jest AMORTYZOWANY: n operacji kosztuje O(n) łącznie, czyli STAŁY "
                 "średni koszt O(1) na operację. WARUNEK: przerzucać tylko wtedy, gdy stos "
                 "wyjściowy jest PUSTY — inaczej psuje się kolejność FIFO."
             ),
             expect="Dwa stosy: enqueue na wejściowy, dequeue przerzuca wszystko na wyjściowy "
                    "gdy pusty; koszt amortyzowany O(1), każdy element przerzucany raz.")
]


def fill() -> None:
    register(_T)
