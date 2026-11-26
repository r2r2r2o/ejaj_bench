"""en-v-gerund-infinitive — English: gerund vs infinitive (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have
from localbench.tasks._internal.meaning_guards import wrap as meaning_guard

_T: list[Task] = [
    Task(key="en-v-gerund-infinitive", domain="angielski", difficulty=4, tags=["statyczna"],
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
             expect="stop + -ing = przestać; stop + to = zatrzymać się, by. To samo: remember/forget/regret.")
]


def fill() -> None:
    register(_T)
