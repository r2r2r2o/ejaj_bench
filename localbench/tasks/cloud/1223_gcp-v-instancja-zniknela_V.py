"""gcp-v-instancja-zniknela — GCP: maszyna w grupie sama się zrestartowała i straciła dane

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="gcp-v-instancja-zniknela", domain="gcp", difficulty=4,
             tags=["statyczna"],
             title="GCP: maszyna w grupie sama się zrestartowała i straciła dane",
             prompt=(
                 "Maszyna należąca do grupy zarządzanej została zastąpiona nową, a pliki "
                 "zapisane lokalnie zniknęły. Wyjaśnij, dlaczego tak działa ten mechanizm "
                 "i co trzeba zmienić w projekcie."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["szablon", "template", "tworzon", "odtwarz", "deklaracj"],
                 ["stan", "ulotn", "efemeryczn", "dysk", "lokalny", "ginie", "przepada"],
                 ["grupa", "autoscal", "napraw", "health", "zastęp", "zastep", "wymian"],
                 ["magazyn", "trwał", "trwal", "zewnętrzn", "zewnetrzn", "montowan", "sieciow", "sieciow"],
                 ["start", "uruchomieni", "konfiguracj", "skrypt", "nie zapisuj", "bezstanow"],
             ]),
             solution=(
                 "Maszyna w GRUPIE ZARZĄDZANEJ jest ODTWARZANA z SZABLONU: grupa pilnuje stanu "
                 "deklarowanego, więc po awarii, skalowaniu albo ręcznym usunięciu tworzy NOWĄ "
                 "instancję z szablonu. DYSK LOKALNY jest ULOTNY i PRZEPADA razem z instancją. "
                 "Dane trwałe muszą leżeć w MAGAZYNIE SIECIOWYM montowanym przy starcie albo w "
                 "usłudze zarządzanej. Druga zasada: instancja ma być BEZSTANOWA — wszystko, co "
                 "potrzebne do działania, odtwarza KONFIGURACJA i SKRYPT URUCHOMIENIOWY, bo "
                 "ręczne zmiany na maszynie też znikną przy następnej wymianie."
             ),
             expect="Szablon i odtwarzanie; dysk lokalny ulotny, dane w magazynie sieciowym, instancja bezstanowa.")
]


def fill() -> None:
    register(_T)
