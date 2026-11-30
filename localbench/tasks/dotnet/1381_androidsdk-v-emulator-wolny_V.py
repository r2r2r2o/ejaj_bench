# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=androidsdk-v-emulator-wolny
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_natywny_dotnet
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
"""androidsdk-v-emulator-wolny — Android SDK: emulator startuje minutami

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="androidsdk-v-emulator-wolny", domain="androidsdk", level=5,
             tags=["statyczna"],
             title="Android SDK: emulator startuje minutami",
             prompt=(
                 "Emulator włącza się bardzo długo i zjada procesor. Wyjaśnij, od czego zależy "
                 "wydajność i co zmienić w konfiguracji."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["akceleracj", "haxm", "hyper-v", "kvm", "wirtualizacj"],
                 ["architektur", "x86", "arm", "abi", "obraz systemu"],
                 ["snapshot", "migawk", "quick boot", "zapisan stan"],
                 ["gpu", "grafika", "sprzętow", "hardware", "renderow"],
                 ["pamięć", "pamiec", "ram", "heap", "przydzial"],
             ]),
             solution=(
                 "Wydajność zależy przede wszystkim od AKCELERACJI SPRZĘTOWEJ (KVM na Linux, "
                 "WHPX na Windows) — bez niej emulator działa wolno. HAXM jest historyczny: "
                 "Android Emulator 36.2 i nowszy go nie używa. "
                 "Druga rzecz: ARCHITEKTURA obrazu systemu — X86_64 zamiast ARM na komputerze x86. "
                 "Trzecia: SNAPSHOT/QUICK BOOT zamiast zimnego startu. Czwarta: tryb GPU "
                 "(sprzętowy rendering). Piąta: rozsądny PRZYDZIAŁ RAM i heap, bo zbyt mały "
                 "wymusza ciągłe odśmiecanie."
             ),
             expect="Akceleracja (KVM/WHPX), odpowiedni obraz systemu, snapshoty, GPU i RAM.")
]


def fill() -> None:
    register(_T)
