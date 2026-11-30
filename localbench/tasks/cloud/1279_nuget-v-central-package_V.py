# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=nuget-v-central-package
# verifier_kind=consistency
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
"""nuget-v-central-package — NuGet: wersja pakietu nadpisana przez inny projekt (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='nuget-v-central-package', domain='nuget',
             level=5,
             tags=['statyczna'],
             title='NuGet: wersja pakietu nadpisana przez inny projekt (V)',
             prompt='Rozwiązanie ma wiele projektów i każdy deklaruje wersję tego samego pakietu. Budowanie przechodzi lokalnie, a na serwerze bierze się inna wersja. Jak to ujednolicić?',
             max_tokens=950,
             evaluator=must_have([
                 ['central', 'directory.packages.props', 'zarządzanie wersjami'],
                 ['managepackagesversionscentrally', 'centrally'],
                 ['rozjazd', 'najwyższą', 'najwyzsza', 'najbliższą', 'najblizsza'],
                 ['directory.packages.props', 'managepackageversionscentrally'],
             ]),
             solution='Wersje pakietów są przenoszone do jednego pliku (Directory.Packages.props) i zarządzane CENTRALNIE: projekt deklaruje tylko użycie pakietu, a wersja jest w JEDNYM miejscu dla WSZYSTKICH PROJEKTÓW. Włącza to właściwość ManagePackageVersionsCentrally. Wcześniej każdy projekt mógł mieć własną WERSJĘ, a NuGet wybierał najwyższą albo najbliższą — stąd rozjazd między maszyną a serwerem. Dodatkowo warto pilnować pliku blokady (lock file) i przywracania z niego, żeby wersje były odtwarzalne. Efekt: konflikt wersji przestaje być możliwy, a podniesienie wersji to jedna zmiana w jednym pliku, widoczna w przeglądzie kodu.',
             expect='Wersje pakietów są przenoszone do jednego pliku (Directory.Packages.props) i zarządzane CENTRALNIE: projekt deklaruje tylko użycie pakietu, a wersja jest w JEDNYM miejscu dla WSZYSTKICH PROJEKTÓW.')
]


def fill() -> None:
    register(_T)
