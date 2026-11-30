# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wiedza-v-fizykа-podstawy
# verifier_kind=rubric_judge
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
"""wiedza-v-fizykа-podstawy — Wiedza: masa a ciężar (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wiedza-v-fizykа-podstawy", domain="wiedza", level=5, tags=["statyczna"],
             title="Wiedza: masa a ciężar (very hard)",
             prompt=(
                 "Czym różni się masa od ciężaru? Wyjaśnij, co się zmienia na Księżycu i dlaczego "
                 "jednostki bywają mylone."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["kilogram", "kg", "jednostka masy"],
                 # `n` USUNIĘTE: pojedyncza litera trafiała w 6/8 zdań-śmieci
                 # (wystarczy dowolne słowo z „n" w środku). `niuton` i frazy
                 # „jednostka siły" wystarczają, żeby rozpoznać poprawną odpowiedź.
                 ["niuton", "jednostką siły", "jednostka sily"],
                 ["nie zmienia", "taka sama", "pozostaje", "stała"],
                 ["sześć razy", "6 razy", "1/6", "mniejsz"],
             ]),
             solution=(
                 "MASA to ilość materii, mierzona w KILOGRAMACH (kg) — nie zależy od grawitacji. "
                 "CIĘŻAR to siła, mierzona w NIUTONACH (N) — zależy od przyspieszenia "
                 "grawitacyjnego. Na Księżycu masa NIE ZMIENIA się (jest TAKA SAMA), a ciężar "
                 "maleje około SZEŚĆ RAZY. Mylenie bierze się z języka: mówimy „ważę 70 kg”, a "
                 "podajemy masę."
             ),
             expect="""Masa w kg (niezależna), ciężar w N (zależy od g); na Księżycu masa ta sama, ciężar ~6× mniejszy.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: niuton, jednostką siły, jednostka sily, nie zmienia, taka sama, pozostaje, stała.""")
]


def fill() -> None:
    register(_T)
