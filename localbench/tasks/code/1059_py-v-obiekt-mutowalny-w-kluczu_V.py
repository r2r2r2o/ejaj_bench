# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=py-v-obiekt-mutowalny-w-kluczu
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""py-v-obiekt-mutowalny-w-kluczu — Python: klucz słownika, który przestał być znajdowany (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="py-v-obiekt-mutowalny-w-kluczu", domain="python", level=5, tags=["edge"],
             title="Python: klucz słownika, który przestał być znajdowany (V)",
             prompt=(
                 "Obiekt klasy własnej jest kluczem w słowniku. Po zmianie jednego z pól "
                 "`dict[obj]` zgłasza `KeyError`, choć ten sam obiekt nadal tam jest. Wyjaśnij "
                 "mechanizm i podaj dwie poprawne strategie."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["hash", "hasz", "skrót", "skrot", "wartość skrótu", "wartosc skrotu"],
                 ["mutowaln", "mutowal", "zmian", "zmienił", "zmienil", "przestał", "przestal"],
                 ["kubełek", "kubel", "koszyk", "bucket", "pozycj", "pozycję", "pozycje"],
                 ["__hash__", "hash__", "hash("],
                 ["__eq__", "eq__", "równoś", "rownos", "tuple", "krotk", "frozen", "niemutowaln", "niemutowal"],
             ]),
             solution=(
                 "Słownik trzyma klucz w KUBEŁKU wyliczonym z jego WARTOŚCI SKRÓTU (`hash()`), a "
                 "`__eq__` służy tylko do rozstrzygania kolizji. Jeśli `__hash__` liczy się z "
                 "MUTOWALNEGO pola, to po ZMIANIE pola zmienia się skrót — obiekt nadal leży w "
                 "starym KUBEŁKU, ale szukanie idzie pod nowy adres i nic nie znajduje. `KeyError` "
                 "jest więc poprawną reakcją, nie awarią: obiekt jest, ale nie tam, gdzie słownik go "
                 "szuka. Dwie poprawne strategie: (1) klucz NIEMUTOWALNY — `tuple`/`frozen "
                 "dataclass`/`namedtuple`, albo `__hash__` liczony wyłącznie z pól, które nigdy się "
                 "nie zmieniają (np. z identyfikatora), a pola zmienne wyłączone z `__eq__`; "
                 "(2) trzymać w słowniku identyfikator (int/str), a obiekt w osobnym miejscu. "
                 "Reguła: klucz musi mieć stały skrót przez całe życie w słowniku. Uwaga: "
                 "`dataclass(frozen=False)` z domyślnym `__eq__` jest NIEHASZOWALNY — i to jest "
                 "właściwy sygnał ostrzegawczy."
             ),
             expect="""hash liczony z mutowalnego pola zmienia się → obiekt w innym kubełku; rozwiązanie: niemutowalny klucz/krotka/frozen albo id zamiast obiektu.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: __hash__, hash__, hash(.""")
]


def fill() -> None:
    register(_T)
