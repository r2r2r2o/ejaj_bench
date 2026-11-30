# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=azure-h-koszt-bezczynny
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
"""azure-h-koszt-bezczynny — Azure: rachunek rośnie, choć aplikacja nie ma ruchu

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="azure-h-koszt-bezczynny", domain="azure", level=3,
             tags=["statyczna"],
             title="Azure: rachunek rośnie, choć aplikacja nie ma ruchu",
             prompt=(
                 "Rachunek za środowisko testowe rośnie co miesiąc, mimo że nikt go nie używa. "
                 "Zasoby są zatrzymane. Wskaż dwa mechanizmy, które mimo to naliczają opłaty, "
                 "i sposób ich wyłączenia."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["dysk", "storage", "magazyn", "dane na dysku", "trwały", "trwaly"],
                 ["adres", "ip", "publiczny", "publiczne", "statyczn"],
                 ["zatrzymanie", "stop", "deallocat", "zwolnien", "przydział"],
                 ["usunięcie", "usunac", "usunąć", "skalowanie do zera", "automatyzacj", "harmonogram"],
             ]),
             solution=(
                 "Zatrzymanie maszyny nie usuwa dwóch rzeczy. Pierwsza: DYSKI i dane w MAGAZYNIE "
                 "są TRWAŁE i naliczane niezależnie od stanu maszyny — trzeba je USUNĄĆ albo "
                 "przenieść do tańszej warstwy. Druga: PUBLICZNY ADRES IP jest rezerwowany, "
                 "dopóki istnieje, i za nieużywany też się płaci. Sama operacja ZATRZYMANIA ma "
                 "dwa warianty — jeden zwalnia PRZYDZIAŁ sprzętu (deallocate), drugi tylko "
                 "wyłącza system, więc opłata za rdzenie zostaje. Rozwiązanie systemowe: "
                 "HARMONOGRAM/AUTOMATYZACJA, która usuwa środowisko poza godzinami pracy."
             ),
             expect="Trwałe dyski i zarezerwowany adres IP; deallocate vs stop oraz automatyzacja.")
]


def fill() -> None:
    register(_T)
