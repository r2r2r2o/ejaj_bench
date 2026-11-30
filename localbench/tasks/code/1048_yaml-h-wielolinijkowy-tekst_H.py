# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=yaml-h-wielolinijkowy-tekst
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=web_api_formaty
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
"""yaml-h-wielolinijkowy-tekst — YAML: `|` a `>` (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="yaml-h-wielolinijkowy-tekst", domain="yaml", level=4, tags=["edge", "statyczna"],
             title="YAML: `|` a `>` (hard)",
             prompt=(
                 "W konfiguracji jest blok tekstu opisowego i skrypt wielolinijkowy. Czym różni się "
                 "zapis z pionową kreską od zapisu ze znakiem `>` i który wybrać gdzie?"
             ),
             max_tokens=500,
             evaluator=must_have([
                 ['nowe linie', 'nowych linii', 'zachowuje podział', 'każda linia osobno', 'zachowuje znaki końca wiersza'],
                 ['złożenie', 'zlozenie', 'skleja spacjami', 'zamienia na spacje', 'jedną linię', 'zastępuje pojedyncze przejścia', 'zastepuje pojedyncze przejscia'],
                 ['skryptów i poleceń', 'skryptow i polecen', 'polecenia do wykonania', 'uruchomienie', 'shebang', 'skrypt powłoki', 'skrypt powloki'],
                 ['akapit', 'akapicie', 'proza', 'prozy', 'ciągły tekst', 'ciagly tekst'],
             ]),
             solution=(
                 "Pionowa kreska (`|`) zachowuje NOWE LINIE — każda linia zostaje osobną linią, "
                 "więc nadaje się do SKRYPTÓW i poleceń. Nawias kątowy (`>`) ZŁOŻENIE (folded): "
                 "pojedyncze nowe linie zamienia na SPACJE, więc daje ciągły akapit — dobry do "
                 "OPISÓW/prozy. Dodatkowo `|-` ucina końcowy znak nowej linii, a `>+` go zachowuje."
             ),
             expect="""| zachowuje nowe linie (skrypty), > skleja spacjami (akapity).

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: skryptów i poleceń, skryptow i polecen, polecenia do wykonania, uruchomienie, shebang, skrypt powłoki, skrypt powloki.""")
]


def fill() -> None:
    register(_T)
