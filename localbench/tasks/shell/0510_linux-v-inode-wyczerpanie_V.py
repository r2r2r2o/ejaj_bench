# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=linux-v-inode-wyczerpanie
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
"""linux-v-inode-wyczerpanie — Linux: brak miejsca mimo wolnego dysku

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="linux-v-inode-wyczerpanie", domain="linux", level=5,
             title="Linux: brak miejsca mimo wolnego dysku",
             prompt=(
                 "Zapis pliku kończy się komunikatem o braku miejsca, choć narzędzie do zajętości "
                 "pokazuje dużo wolnego. Wyjaśnij możliwe przyczyny i sposób diagnozy."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["inode", "i-węzł", "i-węzł"],
                 ["milion", "dużo małych", "wiele małych plików"],
                 ["df -i", "df -i"],
                 ["usunięt", "otwart", "trzymany przez proces", "lsof"],
                 ["zarezerwowan", "5%", "root", "tune2fs"],
                 ["przydział", "quota", "limit", "cgroup"],
             ]),
             solution=(
                 "Najczęstsza przyczyna to wyczerpanie I-WĘZŁÓW: jeśli powstało bardzo dużo MAŁYCH "
                 "plików, skończyły się numery, choć bajty są wolne. Diagnoza: `df -i` obok zwykłego "
                 "`df -h`. Druga przyczyna to pliki USUNIĘTE, ale nadal TRZYMANE PRZEZ PROCES — "
                 "miejsce wraca dopiero po zamknięciu deskryptora, co pokazuje `lsof +L1`. Trzecia: "
                 "zajęta przestrzeń ZAREZERWOWANA dla roota (domyślnie 5%) albo PRZYDZIAŁ z quoty "
                 "lub limitu cgroup, których zwykłe liczenie nie pokazuje."
             ),
             expect="""Inody (df -i), usunięte ale otwarte pliki (lsof), rezerwa roota, quota.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: inode, i-węzł, i-węzł, milion, dużo małych, wiele małych plików.""")
]


def fill() -> None:
    register(_T)
