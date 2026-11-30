# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=docker-u-warstwy-a-rozmiar
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=infra_chmura_devops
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
"""docker-u-warstwy-a-rozmiar — Docker: obraz rośnie mimo czyszczenia w tej samej warstwie (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='docker-u-warstwy-a-rozmiar', domain='docker',
             level=6,
             tags=['statyczna'],
             title='Docker: obraz rośnie mimo czyszczenia w tej samej warstwie (U)',
             prompt='Obraz waży gigabajty, choć na końcu usunięto pliki tymczasowe i cache. W tej samej instrukcji pobieranie i czyszczenie. Co decyduje o rozmiarze obrazu?',
             max_tokens=1100,
             evaluator=must_have([
                 ['warstwa', 'warstwy', 'warstw'],
                 ['nie zmniejsza obrazu', 'historii warstw', 'zasłania', 'zaslania'],
                 ['jednej instrukcji', 'rozdzielenie', 'rozdzielenie ich'],
                 ['wieloetapowe', 'artefakty', 'etap budowania'],
             ]),
             solution='Obraz składa się z WARSTW. Plik utworzony i usunięty w jednej instrukcji RUN nie pozostaje w końcowej warstwie tej instrukcji. Natomiast usunięcie pliku pochodzącego z wcześniejszej warstwy nie zmniejsza obrazu: kolejna warstwa go zasłania, ale wcześniejsze dane pozostają. Sprawdź historię warstw, rozmiar obrazu bazowego i pozostałe artefakty. WIELOETAPOWE budowanie pozwala skopiować do obrazu wynikowego tylko potrzebne artefakty zamiast narzędzi budowania.', expect="""Obraz składa się z WARSTW. Plik utworzony i usunięty w jednej instrukcji RUN nie pozostaje w końcowej warstwie tej instrukcji. Natomiast usunięcie pliku pochodzącego z wcześniejszej warstwy nie zmniejsza obrazu: kolejna warstwa go zasłania, ale wcześniejsze dane pozostają. Sprawdź historię warstw, rozmiar obrazu bazowego i pozostałe artefakty. WIELOETAPOWE budowanie pozwala skopiować do obrazu wynikowego tylko potrzebne artefakty zamiast narzędzi budowania.""")
]


def fill() -> None:
    register(_T)
