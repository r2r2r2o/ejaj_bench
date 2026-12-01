# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ps-h-pipelina-obiekty
# verifier_kind=consistency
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
"""ps-h-pipelina-obiekty — PowerShell: porównanie działa inaczej niż w powłoce tekstowej

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

from localbench.answer_fields import presentation_text
from localbench.util import fold_diacritics


def _pipeline(text: str, _ref: str = '') -> tuple[float, str]:
    body = fold_diacritics(presentation_text(text).lower())
    phrase = r'[^.;\n]{0,65}'
    objects = re.search(rf'(?:potok\w*|rur\w*|polecenie){phrase}\b(?:przekaz\w*|plyn\w*|zwrac\w*|przesyl\w*|dostarcz\w*){phrase}\bobiekt\w*|'
                        rf'\bobiekt\w*{phrase}\b(?:plyn\w*|przechodz\w*){phrase}\bpotok\w*', body)
    display = re.search(rf'(?:ekran\w*|konsol\w*|wyswietl\w*){phrase}\b(?:sformat\w*|formatowa\w*|widok\w*|reprezentac\w*)|'
                        rf'\b(?:sformat\w*|formatowa\w*|widok\w*){phrase}\b(?:ekran\w*|konsol\w*|wyswietl\w*)', body)
    property_value = re.search(rf'\b(?:wyb\w*|pobierz\w*|odwol\w*|odczyt\w*|select-object|select)'
                               rf'{phrase}\b(?:wlasciwosc\w*|property)\b', body)
    compare = re.search(rf'porown\w*{phrase}\b(?:wartosc\w*|typ\w*|liczb\w*|wlasciwosc\w*)|'
                        rf'\b(?:wartosc\w*|typ\w*){phrase}\bporown\w*', body)
    contradiction = re.search(rf'\b(?:potok\w*|rur\w*){phrase}\bnie (?:przekaz\w*|przesyl\w*|przenos\w*){phrase}\bobiekt\w*|'
                              rf'\b(?:potok\w*|rur\w*){phrase}\b(?:tylko|wylacznie)\s+(?:tekst\w*|lancuch\w*)', body)
    score = sum(bool(v) for v in (objects, display, property_value, compare)) / 4
    return (score if objects and not contradiction else min(score, 0.5)), 'potok obiektów / widok / wybór właściwości / porównanie'

_T: list[Task] = [
    Task(key="ps-h-pipelina-obiekty", domain="powershell", level=4,
             tags=["edge", "statyczna"],
             title="PowerShell: porównanie działa inaczej niż w powłoce tekstowej",
             prompt=(
                 "Skrypt PowerShell porównuje to, co zwróciło polecenie, z tym, co widać na ekranie, i "
                 "zawsze dostaje fałsz. Wyjaśnij, dlaczego wynik w potoku nie jest tym samym co "
                 "jego postać przy wypisywaniu, i jak porównywać dane poprawnie."
             ),
             max_tokens=600,
             evaluator=_pipeline,
             solution=(
                 "Rurą płyną OBIEKTY, nie TEKST. Wynik polecenia to obiekt ze WŁAŚCIWOŚCIAMI, a "
                 "to, co widzisz na ekranie, jest tylko SFORMATOWANYM widokiem. Porównanie "
                 "obiektu z LICZBĄ jest więc porównaniem różnych TYPÓW i daje fałsz, choć "
                 "wygląda na równość. Poprawnie: WYBRAĆ właściwość (select) albo odwołać się do "
                 "niej bezpośrednio, porównywać konkretną WARTOŚĆ, a w razie potrzeby jawnie "
                 "RZUTOWAĆ na typ LICZBOWY. Ta sama zasada wyjaśnia, dlaczego „dopasowanie "
                 "tekstu” działa na formatowaniu, a nie na danych, i dlaczego sortowanie bywa "
                 "alfabetyczne zamiast liczbowe."
             ),
             expect="Rurą płyną obiekty, ekran pokazuje sformatowany tekst; porównywać właściwość z rzutowaniem.")
]


def fill() -> None:
    register(_T)
