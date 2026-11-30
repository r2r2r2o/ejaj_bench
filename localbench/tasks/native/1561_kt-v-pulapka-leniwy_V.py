# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=kt-v-pulapka-leniwy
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
"""kt-v-pulapka-leniwy — Kotlin: wartość liczona raz, a zmienia się w czasie

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="kt-v-pulapka-leniwy", domain="kotlin", level=5,
             title="Kotlin: wartość liczona raz, a zmienia się w czasie",
             prompt=(
                 "Pole z opóźnionym inicjowaniem zwraca pierwszą obliczoną wartość, także po "
                 "zmianie danych wejściowych. Wyjaśnij, dlaczego tak działa, i jak wybrać "
                 "między dwoma trybami inicjowania w czasie."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["raz", "jednokrotn", "zapamięt", "zapamiet", "pierwsz", "cache", "buforuj"],
                 ["wątk", "watek", "thread", "współbieżn", "wspolbiezn", "synchroniczn"],
                 ["przy każdym", "za każdym razem", "od nowa", "ponown", "nie pamięta", "nie zapamiętuje", "nie zapamietuje"],
                 ["delegacj", "delegate", "lazy", "leniw", "getter", "właściwośc", "wlasciwosc"],
             ]),
             solution=(
                 "Inicjowanie LENIWE liczy wartość przy pierwszym użyciu i ZAPAMIĘTUJE ją na "
                 "stałe — to cecha, nie błąd. Dlatego po zmianie danych wejściowych nadal widać "
                 "PIERWSZĄ wartość. Drugi tryb to właściwość z GETTEREM, liczona OD NOWA przy "
                 "każdym odczycie. Wybór: LENIWE dla danych, które są niezmienne po "
                 "zainicjowaniu i drogie (konfiguracja, klient połączenia), getter dla wartości "
                 "zależnych od zmiennego stanu. Sprawa wątków: domyślne leniwe inicjowanie jest "
                 "SYNCHRONIZOWANE (bezpieczne, ale z blokadą); istnieją tryby bez synchronizacji "
                 "dla sytuacji, gdy dostęp jest jednoWĄTKOWY — wtedy trzeba to wiedzieć, bo "
                 "inaczej jest wyścig."
             ),
             expect="""Leniwe liczy raz i zapamiętuje; getter liczy od nowa. Domyślnie synchronizowane.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: wątk, watek, thread, współbieżn, wspolbiezn, synchroniczn.""")
]


def fill() -> None:
    register(_T)
