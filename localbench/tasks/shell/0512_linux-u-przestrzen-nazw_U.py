# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=linux-u-przestrzen-nazw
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
"""linux-u-przestrzen-nazw — Linux: proces widzi inny system plików

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="linux-u-przestrzen-nazw", domain="linux", level=6,
             title="Linux: proces widzi inny system plików",
             prompt=(
                 "Dwa procesy na tej samej maszynie widzą inne wersje tego samego pliku, a trzeci nie "
                 "widzi go wcale. Opisz mechanizmy, które to tłumaczą, i jak to sprawdzić."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["mount namespace", "przestrzeń nazw", "namespace"],
                 ["chroot", "pivot_root", "unshare"],
                 ["montowan", "bind", "nakładk", "overlay"],
                 ["symlink", "dowiązani", "ścieżk"],
                 ["proc/pid", "ns/", "readlink", "inspekcj"],
                 ["kontener", "docker", "cgroup"],
             ]),
             solution=(
                 "Różne widoki systemu plików dają PRZESTRZENIE NAZW (mount namespace): każda ma "
                 "własną tablicę montowań, więc ten sam plik może być w jednej wersji z "
                 "MONTOWANIA bind albo warstwy OVERLAY, a w innej z oryginału. Drugi mechanizm to "
                 "CHROOT (albo `pivot_root`/`unshare`), który zmienia katalog główny procesu — "
                 "wtedy ścieżka prowadzi zupełnie gdzie indziej. Trzeci: proces może mieć inny "
                 "bieżący katalog albo widzieć inny SYMLINK. Sprawdzenie: porównać `readlink` na "
                 "wpisach w `proc` / `ns` obu procesów i obejrzeć ich tablice montowań. To "
                 "standardowe zachowanie KONTENERÓW, nie usterka."
             ),
             expect="""Mount namespace, chroot, bind/overlay; diagnoza przez proc/PID/ns i mountinfo.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: symlink, dowiązani, ścieżk, kontener, docker, cgroup.""")
]


def fill() -> None:
    register(_T)
