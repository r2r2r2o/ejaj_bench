# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=linux-u-ulimit-proces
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
"""linux-u-ulimit-proces — Linux: limit deskryptorów a działający proces

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="linux-u-ulimit-proces", domain="linux", level=6,
             title="Linux: limit deskryptorów a działający proces",
             prompt=(
                 "Serwer odrzuca nowe połączenia, gdy liczba otwartych plików przekroczy tysiąc. "
                 "Podniesienie limitu w konfiguracji nie pomogło. Wyjaśnij dlaczego i co zrobić."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["ulimit", "rlimit", "limit"],
                 ["proces", "uruchomion", "restart", "nowy"],
                 ["soft", "hard", "miękk", "tward"],
                 ["limits.conf", "systemd", "limitnofile", "limits.d"],
                 ["dziedzicz", "przejmuje", "od rodzica", "przy starcie"],
                 ["getrlimit", "proc/", "sprawdz", "weryfikacj"],
             ]),
             solution=(
                 "Limit `ULIMIT` jest przypisany do PROCESU w chwili jego startu i DZIEDZICZONY po "
                 "rodzicu — zmiana pliku konfiguracyjnego nie działa wstecz. Trzeba ZRESTARTOWAĆ "
                 "proces (albo całą usługę), żeby nowy limit został PRZYJĘTY. Drugi warunek: "
                 "wartość musi mieścić się w twardym limicie (`HARD`), bo miękkiego nie podniesiesz "
                 "ponad twardy bez uprawnień. Miejsce ustawienia zależy od drogi startu: "
                 "`/etc/security/limits.conf` i `limits.d` działają dla logowania PAM, a usługa "
                 "systemd potrzebuje `LimitNOFILE=` w jednostce. Weryfikacja: odczytać bieżącą "
                 "wartość z `proc` albo przez `getrlimit`, nie z pliku."
             ),
             expect="""Limit dziedziczony przy starcie — trzeba restartu; LimitNOFILE dla systemd.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: soft, hard, miękk, tward, getrlimit, proc/, sprawdz, weryfikacj.""")
]


def fill() -> None:
    register(_T)
