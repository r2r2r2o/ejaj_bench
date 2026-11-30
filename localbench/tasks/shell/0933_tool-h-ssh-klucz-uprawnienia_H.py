# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=tool-h-ssh-klucz-uprawnienia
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
"""tool-h-ssh-klucz-uprawnienia — Narzędzia: odmowa klucza SSH

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="tool-h-ssh-klucz-uprawnienia", domain="narzedzia", level=4, tags=["edge", "statyczna"],
             title="Narzędzia: odmowa klucza SSH",
             prompt=(
                 "Połączenie z kluczem kończy się odmową, choć klucz publiczny jest u celu. "
                 "Wskaż najczęstsze przyczyny po stronie uprawnień i konfiguracji."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["0600", "600", "400"],
                 ["0700", "700"],
                 ["uprawnieni", "chmod", "tryb"],
                 ["verbose", "-vvv", "log", "diag"],
             ]),
             solution=(
                 "Najczęstsza przyczyna: plik klucza prywatnego ma zbyt szerokie UPRAWNIENIA — "
                 "musi być `0600` (albo `0400`), a katalog `~/.ssh` w trybie `0700`. Druga: zły "
                 "właściciel pliku. Trzecia: agent podstawia inny klucz niż myślisz, więc serwer "
                 "odrzuca ofertę. Czwarta: `~/.ssh/authorized_keys` ma zły tryb albo zły właściciel "
                 "po stronie docelowej. Diagnostyka zawsze przez tryb `-vvv`, który pokazuje, "
                 "które klucze były oferowane i na jakim etapie uwierzytelnianie padło."
             ),
             expect="""0600 na kluczu, 0700 na katalogu; -vvv pokazuje oferowane klucze.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: uprawnieni, chmod, tryb.""")
]


def fill() -> None:
    register(_T)
