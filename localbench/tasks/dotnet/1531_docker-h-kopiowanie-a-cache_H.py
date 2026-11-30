# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=docker-h-kopiowanie-a-cache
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""docker-h-kopiowanie-a-cache — Docker: kolejność COPY a cache warstw (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='docker-h-kopiowanie-a-cache', domain='docker', level=4, tags=["edge", "statyczna"],
             title='Docker: kolejność COPY a cache warstw (H)',
             prompt='Po dodaniu jednej linii do README kompilacja obrazu znowu instaluje wszystkie zależności od zera. Jak to naprawić?',
             max_tokens=900,
             evaluator=must_have([
                 ['cache', 'pamięc podreczn', 'pamięci podręcznej', 'warstw'],
                 ['copy', 'kolejnośc', 'kolejnosc', 'przed'],
                 ['lock', 'package.json', 'requirements', 'go.sum'],
                 ['install', 'npm ci', 'pip install', 'osobna warstwa'],
             ]),
             solution='Każda instrukcja tworzy WARSTWĘ, a cache jest unieważniany dla danej warstwy i WSZYSTKICH KOLEJNYCH, gdy zmieni się jej kontekst. Jeśli „COPY . .” stoi PRZED instalacją zależności, to zmiana README unieważnia warstwę kopiowania, a wraz z nią wszystko dalej — w tym instalację zależności. Naprawa: kopiuj najpierw TYLKO pliki opisujące zależności (package.json + package-lock.json, requirements.txt, go.sum), potem npm ci / pip install, a DOPIERO na końcu COPY reszty kodu. Wtedy zmiana pliku źródłowego trafia w cache instalacji i budowa jest szybka. Dodatkowo: używaj npm ci (zgodne z lockfile, deterministyczne), nie npm install; a .dockerignore ogranicza kontekst i przyspiesza wysyłkę. Reguła ogólna: od najmniej zmiennych do najbardziej zmiennych.',
             expect="""COPY . . przed instalacją unieważnia cache: zmiana README kasuje warstwę zależności. Kopiuj najpierw pliki lockfile, instaluj, a kod kopiuj na końcu.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: install, npm ci, pip install, osobna warstwa.""")
]


def fill() -> None:
    register(_T)
