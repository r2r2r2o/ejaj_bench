# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ds-lru-kod
# verifier_kind=exec
# execution_requirement=always
# capability_group=algorytmy_struktury_krypto
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=kod
# === TASK-SPEC-V3 END ===
"""ds-lru-kod — Struktury: cache LRU z wygasaniem (kod)

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="ds-lru-kod", domain="struktury_danych", level=3, lang="pl",
         title="Struktury: cache LRU z wygasaniem (kod)",
         prompt=("Zaimplementuj klasę `TTLCache(capacity, ttl)` — cache LRU, w którym KAŻDY wpis "
                 "ma dodatkowo czas życia. `put(key, value, czas)` zapisuje wpis w chwili `czas`. "
                 "`get(key, czas)` zwraca −1, gdy klucza nie ma ALBO gdy od zapisu minęło więcej "
                 "niż `ttl` (wpis wygasły przestaje zajmować miejsce). Przy przepełnieniu usuń "
                 "najdawniej używany wpis. Zwróć kod w ```python."),
         max_tokens=2100, kind="code",
         test_code="""\
def _test():
    # 1) czyste LRU: 'a' odswiezone, wiec wypada 'b'
    c = TTLCache(2, 100)
    c.put('a', 1, 0); c.put('b', 2, 0)
    assert c.get('a', 10) == 1
    c.put('c', 3, 10)
    assert c.get('b', 20) == -1, 'b powinno wypasc jako najdawniej uzywane'
    # 2) wygasanie po ttl
    c2 = TTLCache(2, 50)
    c2.put('x', 9, 0)
    assert c2.get('x', 40) == 9
    assert c2.get('x', 60) == -1, 'wpis powinien wygasnac po ttl'
    # 3) wygasly wpis nie zajmuje miejsca w pojemnosci
    c3 = TTLCache(1, 10)
    c3.put('old', 1, 0)
    assert c3.get('old', 100) == -1
    c3.put('new', 2, 100)
    assert c3.get('new', 105) == 2
    # 4) nadpisanie klucza odswieza czas zapisu
    c4 = TTLCache(2, 10)
    c4.put('k', 1, 0)
    c4.put('k', 2, 5)
    assert c4.get('k', 12) == 2
    # Równość ttl jest jeszcze ważna; dopiero więcej niż ttl wygasa.
    c5 = TTLCache(2, 10)
    c5.put('edge', 7, 0)
    assert c5.get('edge', 9) == 7
    assert c5.get('edge', 10) == 7
    assert c5.get('edge', 11) == -1
    # A jest najnowsze wg LRU, ale wygasło; B jest starsze wg LRU, lecz żywe.
    c6 = TTLCache(2, 10)
    c6.put('A', 1, 0); c6.put('B', 2, 5)
    assert c6.get('A', 9) == 1
    c6.put('C', 3, 11)
    assert c6.get('B', 11) == 2, 'wygasłe A nie może wyprzeć żywego B'
    assert c6.get('A', 11) == -1
    assert c6.get('C', 11) == 3
    # Nadpisanie jest użyciem, nie tylko odnowieniem wartości i terminu ważności.
    c7 = TTLCache(2, 20)
    c7.put('a', 1, 0)
    c7.put('b', 2, 1)
    c7.put('a', 4, 2)
    c7.put('c', 3, 3)
    assert c7.get('b', 3) == -1
    assert c7.get('a', 22) == 4
    assert c7.get('a', 23) == -1, 'odczyt nie zmienia chwili zapisu'
    print('PASS')

_test()
""",
         solution="""\
from collections import OrderedDict


class TTLCache:
    def __init__(self, capacity, ttl):
        self.capacity = capacity
        self.ttl = ttl
        self.data = OrderedDict()      # klucz -> (wartosc, czas_zapisu)

    def _wygasly(self, czas_zapisu, teraz):
        return teraz - czas_zapisu > self.ttl

    def _usun_wygasle(self, teraz):
        # wpisy wygasle nie moga zajmowac miejsca w pojemnosci
        martwe = [k for k, (v, t) in self.data.items() if self._wygasly(t, teraz)]
        for k in martwe:
            del self.data[k]

    def get(self, key, czas):
        if key not in self.data:
            return -1
        wartosc, zapis = self.data[key]
        if self._wygasly(zapis, czas):
            del self.data[key]
            return -1
        self.data.move_to_end(key)     # uzycie odswieza pozycje LRU
        return wartosc

    def put(self, key, value, czas):
        self._usun_wygasle(czas)
        if key in self.data:
            self.data.move_to_end(key)
        self.data[key] = (value, czas)  # nadpisanie odswieza czas zapisu
        if len(self.data) > self.capacity:
            self.data.popitem(last=False)
""",
         expect="""from collections import OrderedDict


class TTLCache:
    def __init__(self, capacity, ttl):
        self.capacity = capacity
        self.ttl = ttl
        self.data = OrderedDict()      # klucz -> (wartosc, czas_zapisu)

    def _wygasly(self, czas_zapisu, teraz):
        return teraz - czas_zapisu > self.ttl

    def _usun_wygasle(self, teraz):
        # wpisy wygasle nie moga zajmowac miejsca w pojemnosci
        martwe = [k for k, (v, t) in self.data.items() if self._wygasly(t, teraz)]
        for k in martwe:
            del self.data[k]

    def get(self, key, czas):
        if key not in self.data:
            return -1
        wartosc, zapis = self.data[key]
        if self._wygasly(zapis, czas):
            del self.data[key]
            return -1
        self.data.move_to_end(key)     # uzycie odswieza pozycje LRU
        return wartosc

    def put(self, key, value, czas):
        self._usun_wygasle(czas)
        if key in self.data:
            self.data.move_to_end(key)
        self.data[key] = (value, czas)  # nadpisanie odswieza czas zapisu
        if len(self.data) > self.capacity:
            self.data.popitem(last=False)
""",)
]


def fill() -> None:
    register(_T)
