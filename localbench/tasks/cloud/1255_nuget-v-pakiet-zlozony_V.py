# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=nuget-v-pakiet-zlozony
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
"""nuget-v-pakiet-zlozony — NuGet: pakiet z wieloma bibliotekami w jednym pliku

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="nuget-v-pakiet-zlozony", domain="nuget", level=5,
             tags=["statyczna"],
             title="NuGet: pakiet z wieloma bibliotekami w jednym pliku",
             prompt=(
                 "Zespół chce wydać jedną paczkę zawierającą kilka powiązanych bibliotek. "
                 "Wyjaśnij zalety i wady takiego podejścia oraz kiedy dzielić wydania."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["jedn", "zbiorcz", "wszystko", "cał", "cala", "kilku", "wielu"],
                 ["wersj", "jednol", "spójn", "spojn", "zgodn", "kompatybiln"],
                 ["przyrost", "rozmiar", "waga", "zbędn", "zbedn", "niepotrzebn", "nadmiar"],
                 ["niezależn", "niezalezn", "osobn", "podział", "podzial", "rozdziel", "wydziel"],
                 ["publikacj", "wydan", "wersjonowan", "cykl", "rytm", "sprzęż", "sprzeż"],
             ]),
             solution=(
                 "Jedna paczka ma realne zalety: WSZYSTKIE biblioteki są w JEDNEJ WERSJI, więc "
                 "nie ma ryzyka niezgodności między nimi, prostsze jest też pobranie i "
                 "dokumentacja. Wady: konsument musi brać CAŁOŚĆ, także to, czego nie używa "
                 "(PRZYROST rozmiaru), a każda poprawka w jednej bibliotece wymusza nowe "
                 "wydanie całości — cykle wydawnicze się SPRZĘGAJĄ. Rozstrzygnięcie: dzielić, gdy "
                 "biblioteki mają NIEZALEŻNE zastosowania, różne tempo zmian albo różne "
                 "zależności; trzymać razem, gdy są używane zawsze razem i muszą być zgodne "
                 "(typowe dla zestawu narzędzi i modelu domenowego). Wariant pośredni: pakiet "
                 "zbiorczy, który tylko zależy od pakietów pojedynczych — daje wygodę jednego "
                 "wpisu, zachowując możliwość wyboru i niezależne wydania."
             ),
             expect="Zaleta jednej wersji i spójności, wady to nadmiar i sprzężone wydania; dzielić przy niezależnych zastosowaniach.")
]


def fill() -> None:
    register(_T)
