# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=linux-h-rozwiniecie-cudzyslow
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
"""linux-h-rozwiniecie-cudzyslow — Linux: cudzysłowy a rozwijanie wzorca

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="linux-h-rozwiniecie-cudzyslow", domain="linux", level=4, tags=["edge", "statyczna"],
             title="Linux: cudzysłowy a rozwijanie wzorca",
             prompt=(
                 "Zmienna zawiera wzorzec z gwiazdką. Po podstawieniu raz gwiazdka działa, a raz nie. "
                 "Wyjaśnij, od czego to zależy, i jak wymusić jedno zachowanie."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["podwójn", "double quote"],
                 ["nie rozwija", "dosłown", "literaln", "bez rozwijania"],
                 ["glob", "rozwijani", "wzorc", "gwiazdk"],
                 ["eval", "bash -c", "bez cudzysłowu", "poza cudzysłowem"],
             ]),
             solution=(
                 "W PODWÓJNYCH cudzysłowach podstawiona zmienna jest traktowana DOSŁOWNIE — gwiazdka "
                 "zostaje znakiem gwiazdki i nie działa jako GLOB, bo rozwijanie wzorca nie obejmuje "
                 "wyniku podstawienia. Bez cudzysłowów albo przez `eval` / `bash -c` wynik "
                 "podstawienia jest ponownie analizowany i gwiazdka zaczyna pasować do nazw plików. "
                 "Stąd reguła: cytuj zmienne zawsze, a gdy naprawdę chcesz rozwinąć wzorzec — "
                 "przekaż go osobnym argumentem i pozwól powłoce rozwinąć go przed wywołaniem."
             ),
             expect="""W cudzysłowach brak globu; bez nich (albo przez eval) wzorzec się rozwija.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: podwójn, double quote, nie rozwija, dosłown, literaln, bez rozwijania.""")
]


def fill() -> None:
    register(_T)
