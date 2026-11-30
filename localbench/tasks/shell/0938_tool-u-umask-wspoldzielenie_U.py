# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=tool-u-umask-wspoldzielenie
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
"""tool-u-umask-wspoldzielenie — Narzędzia: katalog współdzielony przez grupę

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.util import fold_diacritics
import re

def _shared_group_directory(text: str, reference: str = '') -> tuple[float, str]:
    import re

    body = fold_diacritics((text or '').casefold()).replace('`', '')
    group = bool(re.search(r'\b(?:grup\w*|group|chgrp)\b', body))
    inheritance = bool(re.search(
        r'(?<!nie )\b(?:setgid|sgid|grpid|bsdgroups)\b|\bchmod\s+(?:g\+s|[2367][0-7]{3})\b', body,
    ))
    masks = re.findall(r'\bumask\s*(?:=\s*|(?:z\s+)?[0-7]{3,4}\s+na\s+)?([0-7]{3,4})\b', body)
    process_access = bool(masks) and all(int(mask, 8) & 0o060 == 0 for mask in masks)
    if not masks:
        process_access = bool(re.search(r'\bumask\s+[^;\n.]{0,25}\bg=[rwx]*rw[rwx]*', body)
                              or re.search(r'\bmask\w*[^;\n.]{0,40}\bnie\s+usuwa\w*[^;\n.]{0,40}\bodczyt\w*\s+i\s+zapis\w*', body))
    default_acl = bool(re.search(
        r'\b(?:domysln\w*\s+acl|default acl|setfacl\s+[^;\n.]{0,32}(?:-d\b|\bdefault:|\bd:))', body,
    ) and re.search(r'\b(?:rw[x-]?|odczyt\w*\s+i\s+zapis\w*)\b', body))
    acl_masks = re.findall(r'\b(?:m|mask)::([r-][w-][x-])(?=$|[^\w-])', body)
    if any(not mask.startswith('rw') for mask in acl_masks):
        default_acl = False
    group_access = process_access or default_acl
    score = 0.5 * (group and inheritance) + 0.5 * group_access
    return score, f'grupa i dziedziczenie={group and inheritance} | odczyt i zapis={group_access}'

_T: list[Task] = [
    Task(key="tool-u-umask-wspoldzielenie", domain="narzedzia", level=6,
             title="Narzędzia: katalog współdzielony przez grupę",
             prompt=(
                 "W systemie Linux członkowie jednej grupy pracują we wspólnym katalogu. Zwykłe pliki "
                 "tworzone w nim przez aplikacje bez dodatkowych ograniczeń mają od razu należeć "
                 "do grupy zespołu i dawać jej odczyt oraz zapis. Opisz jedną konfigurację, która "
                 "zapewnia oba warunki przy tworzeniu pliku, bez późniejszej ręcznej zmiany uprawnień."
             ),
             max_tokens=750,
             evaluator=_shared_group_directory,
             solution=(
                 "Ustaw grupę zespołu jako grupę katalogu i włącz setgid, np. `chmod 2770 katalog`, "
                 "żeby nowe pliki dziedziczyły grupę katalogu. Ustaw `umask 007` w procesach "
                 "tworzących pliki: żądany tryb 0666 da wtedy 0660. Zamiast zmieniać umask można "
                 "użyć domyślnej ACL katalogu z prawami rw dla grupy i odpowiednią maską ACL. "
                 "Żaden z tych mechanizmów nie doda praw, których aplikacja jawnie nie zażądała."
             ),
             expect="Grupa zespołu i setgid na katalogu; umask zachowujący rw grupy albo odpowiednia domyślna ACL.")
]


def fill() -> None:
    register(_T)
