# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=en-v-gerund-infinitive
# verifier_kind=consistency
# execution_requirement=none
# capability_group=jezyk_instrukcje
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
"""en-v-gerund-infinitive — English: gerund vs infinitive (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have
from localbench.tasks._internal.meaning_guards import wrap as meaning_guard

_T: list[Task] = [
    Task(key="en-v-gerund-infinitive", domain="angielski", level=5, tags=["statyczna"],
             title="English: gerund vs infinitive (very hard)",
             prompt=(
                 "Wyjaśnij różnicę znaczeniową: „I stopped smoking” a „I stopped to smoke”. "
                 "Podaj regułę dla podobnych czasowników."
             ),
             max_tokens=1050,
             evaluator=meaning_guard(must_have([
                 ["przestał palić", "rzucił palenie", "quit", "przestał"],
                 ["zatrzymał się", "aby zapalić", "w celu", "purpose", "cel"],
                 ["gerund", "forma -ing", "czasownik z -ing"],
                 ["infinitive", "bezokolicznik", "to +"],
                 ["remember", "forget", "regret", "try"],
             ]), 'try'),
             solution=(
                 "„I stopped smoking” znaczy PRZESTAŁEM PALIĆ (gerund = czynność, którą przerwano). "
                 "„I stopped to smoke” znaczy ZATRZYMAŁEM SIĘ, ABY ZAPALIĆ (infinitive = cel). "
                 "Reguła: po `stop` GERUND mówi, co przestało się dziać, a INFINITIVE — po co się "
                 "zatrzymano. Czasowniki różnią się znaczeniem: `remember doing` dotyczy "
                 "wspomnienia czynności, a `remember to do` pamiętania o jej wykonaniu. "
                 "`try doing` proponuje wypróbowanie sposobu, także w przyszłości: "
                 "Try sleeping earlier tomorrow; `try to do` oznacza próbę wykonania czynności. "
                 "Nie należy mechanicznie przenosić jednej reguły czasowej na wszystkie czasowniki."
             ),
             expect="""stop + -ing = przestać; stop + to = zatrzymać się, by. To samo: remember/forget/regret.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: przestał palić, rzucił palenie, quit, przestał, zatrzymał się, aby zapalić, w celu, purpose, cel, gerund, forma -ing, czasownik z -ing, infinitive, bezokolicznik, to +.""")
]


def fill() -> None:
    register(_T)
