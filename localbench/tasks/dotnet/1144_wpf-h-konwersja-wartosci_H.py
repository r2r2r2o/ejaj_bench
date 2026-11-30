# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wpf-h-konwersja-wartosci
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
"""wpf-h-konwersja-wartosci — WPF: wartość logiczna pokazuje się jako tekst

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wpf-h-konwersja-wartosci", domain="wpf", level=4,
             tags=["edge", "statyczna"],
             title="WPF: wartość logiczna pokazuje się jako tekst",
             prompt=(
                 "Właściwość typu prawda/fałsz ma sterować widocznością elementu, ale element nie "
                 "zmienia się, a w diagnostyce widać próbę zamiany jednego typu na drugi. Wyjaśnij, "
                 "gdzie leży problem i jak go rozwiązać — jakiego elementu trzeba wtedy użyć, żeby "
                 "zadziałało."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["konwerter", "konwersj", "przeliczan", "mapowan", "tłumacz"],
                 ["widocznośc", "widocznosc", "visible", "ukryty", "collapsed"],
                 ["bool", "logiczn"],
                 ["klas", "interfejs", "zarejestrow", "zasob", "parametr"],
             ]),
             solution=(
                 "Widoczność to nie prawda/fałsz: element ma osobny STAN WIDOCZNOŚCI z kilkoma "
                 "wartościami. Potrzebny jest KONWERTER, który PRZELICZY (ZMAPUJE) wartość "
                 "LOGICZNĄ na właściwy STAN — bo bez niego wiązanie próbuje dopasować typy i "
                 "zawodzi. Konwerter: KLASA implementująca właściwy INTERFEJS, ZAREJESTROWANA jako "
                 "ZASÓB i PODANA w powiązaniu; w środku obsługa obu kierunków, jeśli powiązanie ma "
                 "być dwukierunkowe, oraz wartości domyślnej dla braku danych. Alternatywy bez "
                 "konwertera: właściwość w modelu już w postaci stanu widoczności albo wyzwalacze w "
                 "stylu. Wniosek: wiązanie porównuje typy; jeśli źródło i cel mówią różnymi "
                 "typami, potrzebne jest jawne PRZELICZENIE."
             ),
             expect="Potrzebny konwerter bool→stan widoczności, zarejestrowany jako zasób; albo właściwość już w docelowym typie.")
]


def fill() -> None:
    register(_T)
