# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=webforms-h-sesja-a-sklep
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
"""webforms-h-sesja-a-sklep — WebForms: koszyk w pamięci serwera ginie po restarcie

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="webforms-h-sesja-a-sklep", domain="webforms", level=4,
             tags=["edge", "statyczna"],
             title="WebForms: koszyk w pamięci serwera ginie po restarcie",
             prompt=(
                 "Sklep trzyma zawartość koszyka po stronie aplikacji; po ponownym uruchomieniu "
                 "witryny klienci tracą zawartość, a przy kilku maszynach koszyk bywa niespójny. "
                 "Wyjaśnij przyczyny i wskaż lepsze miejsce przechowywania."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["sesj", "stan", "pamięc", "pamiec", "proces"],
                 ["restart", "recykl", "przeładowan", "przeladowan", "utrat", "ginie", "znika"],
                 ["serwer", "maszyn", "węzł", "wezl", "wiele", "rozproszon", "rozproszon"],
                 ["trwa", "baz", "magazyn", "cookie", "identyfikator", "zapisan"],
             ]),
             solution=(
                 "Dwie przyczyny: (1) stan SESJI trzymany w PAMIĘCI PROCESU znika przy RESTARCIE/"
                 "RECYKLINGU aplikacji, bo był tylko w pamięci; (2) przy WIELU SERWERACH każdy ma "
                 "własną pamięć, więc żądanie trafiające na inną MASZYNĘ/WĘZEŁ widzi pustą sesję, "
                 "chyba że jest przyklejanie sesji (kruche i nierówne). Lepsze miejsce: TRWAŁY "
                 "MAGAZYN — BAZA albo rozproszona pamięć podręczna jako wspólne źródło, z kluczem "
                 "będącym IDENTYFIKATOREM sesji/koszyka z COOKIE. Wtedy restart nie gubi danych, a "
                 "każdy serwer czyta to samo. Dodatkowo: koszyk warto wiązać z kontem, a nie tylko "
                 "z sesją, i mieć politykę wygasania nieużywanych. Uwaga na dane wrażliwe: nie "
                 "trzymać ich w COOKIE jawnie; cookie ma tylko identyfikator."
             ),
             expect="Sesja w pamięci procesu ginie przy restarcie i nie jest wspólna dla serwerów; trwały magazyn z identyfikatorem w cookie.")
]


def fill() -> None:
    register(_T)
