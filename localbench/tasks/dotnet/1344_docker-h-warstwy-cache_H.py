# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=docker-h-warstwy-cache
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
"""docker-h-warstwy-cache — Docker: unieważnianie cache warstw (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="docker-h-warstwy-cache", domain="docker", level=4, tags=["edge", "statyczna"],
             title="Docker: unieważnianie cache warstw (hard)",
             prompt=(
                 "W Dockerfile skopiowanie całego kontekstu następuje wcześniej niż "
                 "instalacja pakietów. Efekt: każda, nawet drobna, zmiana w kodzie "
                 "powoduje ponowną instalację pakietów. Wyjaśnij mechanizm i podaj, "
                 "co zrobić inaczej."
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["warstwa", "warstwie", "layer"],
                 ["unieważni", "uniewazni", "invalidat", "przestaje pasować", "przestaje pasowac", "przebudow"],
                 ["requirements.txt", "requirements"],
                 ["najpierw", "przed", "kolejność", "kolejnosc", "na końcu", "na koncu"],
             ]),
             solution=(
                 'Każda instrukcja tworzy warstwę, a zmiana zawartości unieważnia TĘ '
                 'warstwę i wszystkie po niej. `COPY . .` zmienia się przy każdej edycji '
                 'źródeł, więc warstwa `RUN pip install` po nim też jest przebudowywana. '
                 'Poprawna kolejność: najpierw `COPY requirements.txt .`, potem '
                 '`RUN pip install -r requirements.txt`, a `COPY . .` NA KOŃCU.'
             ),
             expect="""COPY źródeł unieważnia kolejne warstwy; requirements przed COPY . .

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: warstwa, warstwie, layer.""")
]


def fill() -> None:
    register(_T)
