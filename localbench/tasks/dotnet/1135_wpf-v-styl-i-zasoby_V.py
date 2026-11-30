# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wpf-v-styl-i-zasoby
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
"""wpf-v-styl-i-zasoby — WPF: ten sam wygląd kopiowany w wielu widokach

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wpf-v-styl-i-zasoby", domain="wpf", level=5,
             tags=["statyczna"],
             title="WPF: ten sam wygląd kopiowany w wielu widokach",
             prompt=(
                 "Ten sam format przycisków i kolorów jest powtarzany w każdym widoku. Opisz, jak "
                 "to zorganizować w WPF, i co decyduje o tym, który zasób zostanie użyty."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["zasob", "zasób", "slownik", "słownik", "resource", "styl"],
                 ["wspóln", "wspoln", "wielokrotn", "wielu widok", "jedn miejsc", "globaln"],
                 ["zakres", "zasięg", "zasi", "dziedzicz", "hierarch", "poziom"],
                 ["klucz", "nazw", "typ", "domyśln", "domysln", "kolejnośc", "pierwszeństw", "pierwszenstw"],
             ]),
             solution=(
                 "Wydzielić ZASOBY do WSPÓLNEGO SŁOWNIKA (dictionary) włączanego na poziomie "
                 "aplikacji, tak aby STYL i szablony były definiowane JEDEN raz i używane w WIELU "
                 "WIDOKACH. Co decyduje o wyborze: ZAKRES/HIERARCHIA — zasób znaleziony najbliżej "
                 "elementu wygrywa, potem wyżej; oraz KLUCZ/NAZWY: styl jawnie wskazany kluczem "
                 "ma pierwszeństwo przed DOMYŚLNYM dla TYPU, a przy powtórzeniu na tym samym "
                 "poziomie liczy się KOLEJNOŚĆ definicji. Praktyka: warstwy — motyw globalny "
                 "(kolory, rozmiary), style kontrolek, style lokalne widoku; zmiana wyglądu w "
                 "jednym miejscu, przewidywalne nadpisywanie. Uwaga: nadużywanie lokalnych "
                 "zasobów prowadzi do tego samego problemu w innym miejscu."
             ),
             expect="Wspólne słowniki zasobów aplikacji, zakres hierarchii decyduje o wyborze, klucz przed stylem domyślnym.")
]


def fill() -> None:
    register(_T)
