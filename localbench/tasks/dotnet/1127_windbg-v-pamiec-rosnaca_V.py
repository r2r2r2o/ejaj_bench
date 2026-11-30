# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=windbg-v-pamiec-rosnaca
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
"""windbg-v-pamiec-rosnaca — WinDbg: pamięć rośnie z godziny na godzinę

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="windbg-v-pamiec-rosnaca", domain="windbg", level=5,
             tags=["statyczna"],
             title="WinDbg: pamięć rośnie z godziny na godzinę",
             prompt=(
                 "Proces zajmuje coraz więcej pamięci, aż zostaje zrestartowany. Opisz, jak w "
                 "debuggerze podejść do takiego problemu i co pozwala odróżnić dwa różne rodzaje "
                 "przyczyn."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["sterta", "heap", "alokacj", "obiekt", "typ", "rozmiar"],
                 ["statystyk", "podsumowan", "zestawien", "grupowan", "najwięcej", "najwiecej"],
                 ["uchwyt", "handle", "uchwyt", "zasob", "zwalnian", "zwolnien", "wyciek"],
                 ["narast", "wzrost", "przyrost", "porownan", "porownan", "dwa zrzuty", "dwóch zrzutów", "dwoch zrzutow"],
             ]),
             solution=(
                 "Zacząć od STATYSTYK STERTY: podsumowanie według TYPÓW z liczbą i ROZMIAREM "
                 "obiektów pokazuje, co dominuje i rośnie. Potem PORÓWNANIE DWÓCH ZRZUTÓW z "
                 "odstępem czasu: PRZYROST według typu wskazuje sprawcę WZROSTU, a nie tylko "
                 "największego konsumenta. Drugi, odrębny rodzaj przyczyny to WYCIEK ZASOBÓW "
                 "poza stertą — UCHWYTY i obiekty systemowe: wtedy sterta wygląda niewinnie, a "
                 "rośnie liczba UCHWYTÓW/ZASOBÓW i trzeba je zliczyć według typu. Dopiero mając "
                 "typ i wzorzec, przegląda się obiekty i ścieżki, które je trzymają. Wniosek: "
                 "najpierw ZESTAWIENIE i GRUPOWANIE, nie przeglądanie pojedynczych obiektów."
             ),
             expect="Statystyki sterty według typów, porównanie dwóch zrzutów; odróżnić wyciek na stercie od wycieku uchwytów/zasobów.")
]


def fill() -> None:
    register(_T)
