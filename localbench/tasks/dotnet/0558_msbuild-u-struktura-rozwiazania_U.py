# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=msbuild-u-struktura-rozwiazania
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
"""msbuild-u-struktura-rozwiazania — MSBuild: dwadzieścia projektów i każdy z własną kopią ustawień

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="msbuild-u-struktura-rozwiazania", domain="msbuild", level=6,
             tags=["statyczna"],
             title="MSBuild: dwadzieścia projektów i każdy z własną kopią ustawień",
             prompt=(
                 "Rozwiązanie ma wiele projektów, a ustawienia kompilacji są w każdym z osobna i "
                 "rozjeżdżają się. Zaproponuj strukturę plików i wskaż, co jest trudne przy jej "
                 "utrzymaniu."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["wspóln", "wspoln", "centraln", "baz", "import", "dziedzicz", "directory.build"],
                 ["nadpisan", "nadpisuj", "różnic", "roznic", "lokaln", "wyjątk", "wyjatk"],
                 ["wersj", "pakiet", "zależnośc", "zaleznos", "spójn", "spojn", "jedno miejsce", "centraln"],
                 ["przejrzyst", "przejrzystosc", "czytelnośc", "czytelnosc", "ukryt", "magia", "trudn", "know"],
             ]),
             solution=(
                 "Struktura: JEDEN plik wspólny w katalogu nadrzędnym (albo centralne zarządzanie "
                 "pakietami), który ustawia kompilator, wersję języka, katalogi wyjściowe i "
                 "WERSJE PAKIETÓW; projekty dziedziczą to automatycznie i zawierają tylko "
                 "NADPISANIA uzasadnione specyfiką. Trudności: (1) UKRYTA MAGIA — nowy "
                 "członek zespołu nie widzi w pliku projektu, skąd bierze się ustawienie, więc "
                 "potrzebne dokumentacja i konwencja nazw; (2) POKUSA WYJĄTKÓW — każde "
                 "nadpisanie osłabia spójność i z czasem wraca chaos, więc trzeba reguły, kiedy "
                 "wolno; (3) sprzężenie wszystkich projektów z jednym plikiem oznacza, że jego "
                 "zmiana dotyka całości — wymaga przeglądu i testu całego rozwiązania; (4) "
                 "NARZĘDZIA zewnętrzne i generatory czasem nie rozumieją importów pośrednich. "
                 "Bilans: korzyść (jedno miejsce prawdy) jest duża, ale tylko przy dyscyplinie i "
                 "PRZEJRZYSTOŚCI, bo inaczej zamieniasz powielenie na nieodgadywalne zachowanie."
             ),
             expect="""Wspólny plik bazowy i centralne wersje, nadpisania tylko uzasadnione; koszt to ukrycie i sprzężenie.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: przejrzyst, przejrzystosc, czytelnośc, czytelnosc, ukryt, magia, trudn, know.""")
]


def fill() -> None:
    register(_T)
