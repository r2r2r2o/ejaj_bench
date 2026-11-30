# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=webforms-h-viewstate-rozmiar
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
"""webforms-h-viewstate-rozmiar — WebForms: strona wysyła ogromne żądania zwrotne

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="webforms-h-viewstate-rozmiar", domain="webforms", level=4,
             tags=["edge", "statyczna"],
             title="WebForms: strona wysyła ogromne żądania zwrotne",
             prompt=(
                 "Formularz z dużą tabelą edytowalną zwalnia, a w każdym wierszu siedzi po kilka "
                 "pól. Przy każdym kliknięciu przeglądarka przesyła w obie strony znaczną ilość "
                 "danych, których użytkownik nie widzi. Wyjaśnij, skąd się biorą, i jak "
                 "zmniejszyć ich ilość bez psucia działania."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["viewstate", "ukryw", "serializowan"],
                 ["kontrolk", "siatk", "grid", "wiersz"],
                 ["wyłącz", "wylacz", "na poziomie kontrolk", "selektywn"],
                 ["postback", "rozmiar", "bajt", "wielko"],
             ]),
             solution=(
                 "Dane w każdym żądaniu to VIEWSTATE — serializowany STAN wszystkich KONTROLEK "
                 "strony, przenoszony w ukrytym polu. Przy SIATCE z KONTROLKAMI w każdym WIERSZU "
                 "daje ROZMIAR rzędu setek KILOBAJTÓW, powtarzany przy każdym POSTBACKu. Ograniczenie: WYŁĄCZYĆ stan tam, gdzie nie jest potrzebny — "
                 "SELEKTYWNIE, na POZIOMIE KONTROLKI (dane odtwarzane z bazy przy każdym żądaniu "
                 "nie muszą podróżować), a nie globalnie na STRONIE, jeśli inne kontrolki go "
                 "potrzebują. Dodatkowo: zamiast siatki z kontrolkami w każdym wierszu użyć "
                 "lżejszego renderowania, dzielić stronicę, przenosić stan do pamięci serwera "
                 "(przy uważaniu na pamięć i identyfikację użytkownika) i włączyć kompresję. "
                 "Uwaga: wyłączenie stanu zmienia zachowanie — trzeba sprawdzić zdarzenia i "
                 "odtworzenie danych po odświeżeniu."
             ),
             expect="""ViewState serializuje stan kontrolek i rośnie z siatką; wyłączać selektywnie na kontrolkach, stronicować.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: postback, rozmiar, bajt, wielko.""")
]


def fill() -> None:
    register(_T)
