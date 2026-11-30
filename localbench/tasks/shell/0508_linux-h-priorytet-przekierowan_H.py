# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=linux-h-priorytet-przekierowan
# verifier_kind=consistency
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
"""linux-h-priorytet-przekierowan — Linux: kolejność przekierowań i deskryptorów

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have
from localbench.tasks._internal.shard07_review import redirection

_T: list[Task] = [
    Task(key="linux-h-priorytet-przekierowan", domain="linux", level=4, tags=["edge", "statyczna"],
             title="Linux: kolejność przekierowań i deskryptorów",
             prompt=(
                 "Polecenie ma zapisać jednocześnie komunikaty zwykłe i błędy do jednego pliku. "
                 "Dwie wersje wyglądają podobnie, ale dają różne efekty. Wyjaśnij różnicę."
             ),
             max_tokens=650,
             evaluator=redirection(must_have([
                 ["kolejność", "kolejnoś", "od lewej", "najpierw"],
                 ["2>&1", "duplikuje", "kopiuje deskryptor", "wskazuje na"],
                 ["&>", "oba strumienie", "wszystko do pliku"],
                 ["ekran", "terminale", "stdout", "stderr"],
             ])),
             solution=(
                 "Znaczenie ma KOLEJNOŚĆ i to, co dokładnie robi `2>&1`: to nie „sklejenie treści”, "
                 "a skopiowanie bieżącego celu deskryptora 1 na miejsce deskryptora 2. W zapisie "
                 "`cmd >plik 2>&1` najpierw 1 wskazuje plik, potem 2 przejmuje ten sam cel — oba "
                 "strumienie idą do pliku. W odwrotnej kolejności `cmd 2>&1 >plik` deskryptor 2 "
                 "zostaje przy EKRANIE (bo 1 jeszcze celował w terminal), a do pliku trafia tylko "
                 "stdout. Skrót `&>` robi oba przekierowania naraz i jest bezpieczniejszy."
             ),
             expect="""2>&1 kopiuje cel deskryptora; kolejność decyduje, gdzie trafia stderr.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: &>, oba strumienie, wszystko do pliku.""")
]


def fill() -> None:
    register(_T)
