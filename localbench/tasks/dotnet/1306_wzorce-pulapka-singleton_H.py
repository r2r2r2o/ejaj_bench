# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wzorce-pulapka-singleton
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""wzorce-pulapka-singleton — Wzorzec Singleton: pułapka globalnego stanu i testów

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wzorce-pulapka-singleton", domain="wzorce", kind="text", level=4,
             tags=["statyczna", "edge"],
             title="Wzorzec Singleton: pułapka globalnego stanu i testów",
             prompt=("Wzorzec zapewniający dokładnie jedną instancję klasy bywa uznawany za "
                     "antywzorzec. Podaj dwa konkretne problemy, jakie wprowadza (jeden dotyczy "
                     "testów, drugi współbieżności przy leniwej inicjalizacji), i wskaż alternatywę "
                     "opartą na odwróceniu sterowania."),
             max_tokens=800,
             evaluator=must_have([
                 [["globaln", "global"]],
                 # „test" i „współbieżność" są w treści zadania — punkt wymaga nazwy
                 # PROBLEMU (izolacja, kolejność, synchronizacja), nie powtórzenia słów
                 [["kolejnosc", "kolejność", "izolacj", "wspoldzielon", "współdzielon",
                   "mockowanie", "zamockow", "podmienic", "podmienić"]],
                 [["synchronizacj", "blokad", "lock", "double-check", "double check",
                   "wyscig", "wyścig", "race condition"]],
                 [["di", "wstrzykiwan", "injection", "kontener", "scope"]],
             ]),
             expect="Singleton to globalny stan: testy współdzielą instancję i trudno je zamockować "
                    "(kolejność testów ma znaczenie). W wielowątkowości trzeba pilnować inicjalizacji "
                    "(lazy + lock, double-checked locking). Alternatywa: wstrzykiwanie zależności (DI) "
                    "z odpowiednim cyklem życia — jedna instancja w kontenerze zamiast statycznego pola.",
             solution="Globalny stan łamie izolację testów (współdzielona instancja, kolejność ma "
                      "znaczenie, mockowanie boli) i wymaga synchronizacji przy leniwej inicjalizacji "
                      "w wielu wątkach. Zamiast tego DI z cyklem życia singleton w kontenerze — "
                      "jedna instancja, ale wstrzykiwana i podmienialna w testach.")
]


def fill() -> None:
    register(_T)
