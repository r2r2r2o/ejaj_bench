# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=py-u-eq-bez-hash
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_python_dane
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
"""py-u-eq-bez-hash — Python: obiekt równy, a nie znajduje się w słowniku (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="py-u-eq-bez-hash", domain="python",
             level=6,
             title="Python: obiekt równy, a nie znajduje się w słowniku (U)",
             prompt=(
                 # F0418: scenariusz „wstawiono k1 bez __hash__" był niewykonalny
                 # (TypeError) — prompt rozdziela diagnozę TypeError od wariantu
                 # z niespójnym hashem.
                 "Klasa definiuje wyłącznie `__eq__` (bez `__hash__`). Programista próbuje "
                 "wstawić obiekt `k1` jako klucz słownika i dostaje TypeError. Po dodaniu "
                 "`__hash__` liczonego z tożsamości obiektu wstawianie działa, ale dla "
                 "`k2` równego `k1` (`k2 == k1` daje True) `k2 in slownik` zwraca False, "
                 "a `slownik[k2]` rzuca KeyError. Wyjaśnij oba mechanizmy i powiedz, co "
                 "się dzieje z hashowalnością klasy."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["hash", "hasz", "__hash__", "skrót", "skrot"],
                 # Dług-09: gołe „typeerror"/„liczone" łapały sam prompt (0.8);
                 # grupa 2 wymaga konkluzji niehashowalności, grupa 5 spójności.
                 ["nienashowaln", "niehashowaln", "unhashable", "nie jest hashowaln",
                  "nie jest haszowaln", "hash na none", "hash = none"],
                 ["równoś", "rownos", "__eq__", "równości", "rownosci"],
                 ["kontrakt", "umow", "zasada", "gwarancj"],
                 ["na podstawie", "spójne", "spojne", "spójność", "spojnosc",
                  "liczy", "z tych samych", "pola"],
             ]),
             solution=(
                 "W Pythonie HASH i RÓWNOŚĆ muszą być spójne: jeśli `a == b`, to muszą mieć "
                 "TEN SAM HASH. Definiując `__eq__` bez `__hash__`, klasa traci odziedziczony "
                 "`__hash__` (Python ustawia go na None) i jej instancje stają się "
                 "NIEHASHOWALNE — a więc formalnie nie mogą być kluczami w `dict` ani "
                 "elementami `set`; próba wstawienia kończy się TypeError. Jeśli natomiast "
                 "`__hash__` jest zdefiniowany ze złych pól (np. domyślny po tożsamości "
                 "obiektu przy własnym `__eq__`), dochodzi do opisanej sytuacji: `k2 in "
                 "slownik` liczy HASH `k2`, trafia do innego kubełka niż `k1`, i nigdy nie "
                 "porównuje ich przez `__eq__` — dlatego równe obiekty „nie znajdują się”. "
                 "To złamanie KONTRAKTU: równość musi pociągać równość HASHY. Poprawka: "
                 "zdefiniować `__hash__` NA PODSTAWIE tych samych pól, które bierze `__eq__` "
                 "(np. `hash((self.a, self.b))`), a jeśli obiekt ma być MUTOWALNY — nie robić "
                 "go kluczem, bo zmiana pola po wstawieniu zmieni HASH i obiekt „zniknie” ze "
                 "słownika (ten sam mechanizm; Python ma na to osobną pułapkę i dlatego listy "
                 "są niehashowalne). Uwaga na wydajność: HASH jest liczony przy każdym użyciu "
                 "klucza — wstawieniu, sprawdzaniu przynależności i odczycie — więc klucze "
                 "muszą być niezmienne z zasady, a nie tylko z konwencji."
             ),
             expect="""Równość i hash muszą być spójne; __eq__ bez __hash__ czyni klasę niehashowalną, a niezgodny hash psuje wyszukiwanie w słowniku.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: kontrakt, umow, zasada, gwarancj.""")
]


def fill() -> None:
    register(_T)
