"""androidsdk-v-emulator-wolny — Android SDK: emulator startuje minutami

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="androidsdk-v-emulator-wolny", domain="androidsdk", difficulty=4,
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
