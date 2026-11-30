# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wpf-u-wydajnosc-duzych-list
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
"""wpf-u-wydajnosc-duzych-list — WPF: lista dziesięciu tysięcy pozycji przewija się z oporem

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wpf-u-wydajnosc-duzych-list", domain="wpf", level=6,
             tags=["statyczna"],
             title="WPF: lista dziesięciu tysięcy pozycji przewija się z oporem",
             prompt=(
                 "Widok pokazuje bardzo dużo elementów; przewijanie jest płynne tylko na początku, "
                 "a pamięć rośnie. Opisz, jak podejść do problemu i jakie mechanizmy pomagają."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["wirtualizacj", "wirtualizacj", "recykl", "tylko widoczn", "tylko widoczne", "na żądanie"],
                 ["szablon", "złożonośc", "zlozonosc", "uproszczen", "lekki", "prosty", "grafik"],
                 ["stronic", "porcj", "przyrost", "doładowan", "doladowan", "leniw"],
                 ["pomiar", "zmierz", "profil", "czas", "wąskim gardle", "waskim gardle"],
                 ["wiązania", "powiadomien", "konwersj", "wyliczan", "odciąż"],
             ]),
             solution=(
                 "Podstawa to WIRTUALIZACJA: tworzyć i mierzyć tylko elementy WIDOCZNE (z "
                 "RECYKLINGIEM kontenerów) zamiast wszystkich naraz; przy bardzo dużych zbiorach "
                 "dochodzi STRONICOWANIE/PRZYROSTOWE DOŁADOWANIE danych. Drugi czynnik: "
                 "ZŁOŻONOŚĆ SZABLONU — rozbudowane drzewo kontrolek w każdym wierszu kosztuje "
                 "układ i render, więc upraszcza się wizualnie (LEKKI szablon, PROSTY GRAFIK, "
                 "brak efektów). Trzeci: WIĄZANIA i KONWERSJE — zbędne powiadomienia, konwersje "
                 "liczone przy każdej zmianie i WYLICZANE właściwości potrafią zjeść więcej niż "
                 "rysowanie. Czwarty: LENIWE obrazy i zasoby. Metodycznie: POMIAR (co jest WĄSKIM "
                 "GARDŁEM — układ, render, dane czy wiązania), jedna zmiana naraz i porównanie "
                 "przed/po. Wniosek: przy dużych listach wygrywa nie „szybszy kod”, a mniejsza "
                 "liczba elementów do zrobienia."
             ),
             expect="Wirtualizacja z recyklingiem, prosty szablon, stronicowanie danych, pomiar wąskiego gardła, odciążenie wiązań.")
]


def fill() -> None:
    register(_T)
