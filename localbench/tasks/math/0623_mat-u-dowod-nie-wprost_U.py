# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-u-dowod-nie-wprost
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=matematyka_statystyka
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
"""mat-u-dowod-nie-wprost — Matematyka: dowód nie wprost o pierwiastku (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='mat-u-dowod-nie-wprost', domain='matematyka',
             level=6,
             tags=[],
             title='Matematyka: dowód nie wprost o pierwiastku (U)',
             prompt='Udowodnij, że pierwiastek z dwóch nie jest liczbą wymierną. Wskaż, gdzie dokładnie wykorzystujesz założenie i do jakiej sprzeczności dochodzisz.',
             max_tokens=1100,
             evaluator=must_have([
                 # B.2s: odpowiedź 20261112-123120 napisała „pierwiastek z dwóch
                 # NIE JEST LICZBĄ wymierną" (dwa razy) — między „jest" a „wymierną"
                 # stoi rzeczownik „liczbą", więc wzorzec „nie jest wymiern" nie trafiał.
                 # UWAGA: ta sama fraza stoi w PROMPCIE („Udowodnij, że pierwiastek
                 # z dwóch nie jest liczbą wymierną"), więc dodanie jej wprost DOWAŁO
                 # punkt za przepisanie treści (bramka `test_prompt_nie_placi_za_
                 # przepisanie_tresci`: prompt >= 0,50). Dlatego wzorzec wymaga
                 # KONKLUZJI dowodu, a nie samego powtórzenia tezy z zadania.
                 ['niewymiern', 'nie jest wymiern', 'zatem pierwiastek z dwoch nie jest',
                  'wiec pierwiastek z dwoch nie jest', 'sprzecznosc z zalozeniem',
                  'zalozenie bylo falszywe', 'co jest sprzeczne'],
                 ['najmniejsz', 'skrócon', 'skrocen', 'względnie pierwsz', 'wzglednie pierwsz'],
                 ['parzyst', '2k', 'dwa'],
                 ['sprzecznoś', 'sprzecznos', 'sprzeczne'],
             ]),
             solution='Załóżmy NIEWPROST, że pierwiastek z dwóch jest WYMIERNY, czyli równy ułamkowi p/q w postaci SKRÓCONEJ (względnie pierwsze, q różne od zera). Po podniesieniu do kwadratu dostajemy 2q² = p², więc p² jest PARZYSTE, a stąd p jest parzyste: p = 2k. Po podstawieniu 2q² = 4k², czyli q² = 2k², więc q też jest parzyste. To SPRZECZNOŚĆ z założeniem, że ułamek był skrócony — oba są parzyste, więc mają wspólny dzielnik dwa. Wniosek: założenie było fałszywe, więc pierwiastek z dwóch nie jest wymierny. Kluczowy krok to SKRÓCENIE ułamka na początku; bez niego sprzeczność nie wynika.', expect="""Załóżmy NIEWPROST, że pierwiastek z dwóch jest WYMIERNY, czyli równy ułamkowi p/q w postaci SKRÓCONEJ (względnie pierwsze, q różne od zera). Po podniesieniu do kwadratu dostajemy 2q² = p², więc p² jest PARZYSTE, a stąd p jest parzyste: p = 2k. Po podstawieniu 2q² = 4k², czyli q² = 2k², więc q też jest parzyste. To SPRZECZNOŚĆ z założeniem, że ułamek był skrócony — oba są parzyste, więc mają wspólny dzielnik dwa. Wniosek: założenie było fałszywe, więc pierwiastek z dwóch nie jest wymierny. Kluczowy krok to SKRÓCENIE ułamka na początku; bez niego sprzeczność nie wynika.""")
]


def fill() -> None:
    register(_T)
