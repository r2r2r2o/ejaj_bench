# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wzorce-h-singleton-w-testach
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""wzorce-h-singleton-w-testach — Wzorce: singleton, który psuje testy (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wzorce-h-singleton-w-testach", domain="wzorce", level=4,
             tags=["edge"],
             title="Wzorce: singleton, który psuje testy (H)",
             prompt=(
                 "Klasa konfiguracji jest singletonem z metodą `getInstance()`. Testy przechodzą "
                 "pojedynczo, ale w zestawie się psują — kolejność ma znaczenie. Wyjaśnij "
                 "przyczynę i jak to naprawić bez przepisywania całej aplikacji."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["stan", "stanu", "globaln", "współdzielon", "wspoldzielon"],
                 ["między testami", "miedzy testami", "wycieka", "przenosi", "zostaje", "kolejnoś", "kolejnos", "zależn", "zalezn"],
                 ["wstrzykiwan", "dependency injection", "wstrzyk", "interfejs", "abstrakcj"],
                 ["izolacj", "reset", "kasuj", "czyszczen", "śwież", "swiez", "nowa instancj"],
                 ["ukryt", "niejawn", "globaln zależnoś", "globaln zaleznos", "trudn", "nie widać", "nie widac"],
             ]),
             solution=(
                 "Singleton trzyma STAN GLOBALNY, więc jeden test zostawia w nim śmieci i "
                 "następny dostaje je w prezencie — wynik zależy od KOLEJNOŚCI, a nie od kodu pod "
                 "testem. Ten sam problem to UKRYTA (NIEJAWNA) GLOBALNA ZALEŻNOŚĆ: z sygnatury "
                 "funkcji nie widać, że coś czyta singleton, więc nie da się podmienić. Naprawa: "
                 "WSTRZYKIWANIE ZALEŻNOŚCI (dependency injection) — klasa dostaje INTERFEJS w "
                 "konstruktorze, a w testach podaje się zaślepkę; wywołania `getInstance()` "
                 "znikają z logiki. Jeśli pełny refaktor jest zbyt duży: dodać metodę RESET/"
                 "podmiany instancji na czas testu i pilnować IZOLACJI w `setUp`/fixture (świeża "
                 "instancja przed każdym testem). Singleton nie jest „zły” sam w sobie — jest zły "
                 "wtedy, gdy pełni rolę konfiguracji, którą chce się podmieniać."
             ),
             expect="Stan globalny przenoszony między testami, ukryta zależność; DI przez interfejs "
                    "albo reset/fixture dla izolacji.")
]


def fill() -> None:
    register(_T)
