"""en-u-hedging-academic — English: hedging in academic writing (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have
from localbench.tasks._internal.meaning_guards import wrap as meaning_guard

_T: list[Task] = [
    Task(key="en-u-hedging-academic", domain="angielski", difficulty=5, tags=["statyczna"],
             title="English: hedging in academic writing (ultra hard)",
             prompt=(
                 "Zamień zdanie „This proves that social media destroys democracy” na wersję "
                 "akademicką i wyjaśnij, jakie zabiegi zastosowałeś."
             ),
             max_tokens=700,
             evaluator=meaning_guard(must_have([
                 ["suggests", "indicates", "may", "might", "appears", "seems"],
                 ["hedg", "osłabien", "oslabien", " złagodzen", "zlagodzen", "ostrożn"],
                 ["proves", "dowodzi", "nie do udowodnienia", "zbyt kategoryczn", "absolutn"],
                 ["contribute", "contributes to", "is associated with", "correlat", "korelu"],
                 ["not all", "some", "tendenc", "w pewnym stopniu", "ogranicz"],
                 ["evidence", "findings", "badania", "dane wskazuj", "literatura"],
             ]), 'hedge'),
             solution=(
                 "Wersja: „The available EVIDENCE suggests that social media may CONTRIBUTE TO the "
                 "erosion of democratic norms in SOME contexts.” Zastosowane zabiegi: HEDGING — "
                 "czasowniki modalne (`may`, `might`) i słabsze orzeczenia (`suggests`, "
                 "`indicates`) zamiast `proves`; `proves` jest ZBYT KATEGORYCZNY, bo badania "
                 "zwykle nie DOWODZĄ przyczynowości, tylko ją sugerują. Zamiast „destroys” — "
                 "`may contribute to` osłabia pewność, ale zachowuje sugestię częściowej "
                 "przyczynowości; `is associated with` opisuje związek bez twierdzenia o przyczynie. "
                 "Ograniczenie zakresu (`in some contexts`, `not all`, `tendency`) i odniesienie "
                 "do BADAŃ/`findings` zamiast gołej tezy."
             ),
             expect="Hedging: suggests/may, ograniczenie zakresu; may contribute to sugeruje przyczynowość, is associated with wskazuje związek.")
]


def fill() -> None:
    register(_T)
