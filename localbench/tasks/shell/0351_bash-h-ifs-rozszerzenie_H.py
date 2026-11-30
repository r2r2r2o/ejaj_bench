# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=bash-h-ifs-rozszerzenie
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
"""bash-h-ifs-rozszerzenie — Bash: IFS i rozdzielanie słów (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="bash-h-ifs-rozszerzenie", domain="bash", level=4, tags=["edge", "statyczna"],
             title="Bash: IFS i rozdzielanie słów (hard)",
             prompt=(
                 "Pętla `for f in $lista` działa dla prostych nazw, a przy nazwach ze spacjami "
                 "rozbija je na kawałki. Wyjaśnij, co robi powłoka z niecytowaną zmienną."
             ),
             max_tokens=500,
             evaluator=must_have([
                 ['rozdzielanie słów', 'rozdzielaniu slow', 'word splitting', 'dzielenie na slowa'],
                 ['niecytowan', 'cytowanie', 'cudzyslow', 'bez cudzyslowow'],
                 ['tablic', 'array', 'mapfile', 'tablica'],
                 ['spacj w nazwie', 'spacja rozbija', 'nazwy ze spacjami', 'rozpada sie'],
             ]),
             solution=(
                 "Niecytowana zmienna przechodzi przez ROZDZIELANIE SŁÓW po znakach z IFS "
                 "(domyślnie spacja, tab, nowa linia) — dlatego nazwa ze spacjami rozpada się na "
                 "kilka elementów. Poprawka: cytować (`\"$lista\"`, `\"$@\"`) albo trzymać kolekcję "
                 "w TABLICY i iterować po `\"${tablica[@]}\"`, ewentualnie czytać po linii przez "
                 "`mapfile`."
             ),
             expect="""Niecytowana zmienna przechodzi word splitting po IFS; cytuj lub użyj tablicy.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: spacj w nazwie, spacja rozbija, nazwy ze spacjami, rozpada sie.""")
]


def fill() -> None:
    register(_T)
