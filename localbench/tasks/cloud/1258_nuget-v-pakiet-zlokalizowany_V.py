# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=nuget-v-pakiet-zlokalizowany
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
"""nuget-v-pakiet-zlokalizowany — NuGet: biblioteka z zasobami językowymi gubi tłumaczenia

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="nuget-v-pakiet-zlokalizowany", domain="nuget", level=5,
             tags=["statyczna"],
             title="NuGet: biblioteka z zasobami językowymi gubi tłumaczenia",
             prompt=(
                 "Biblioteka ma tłumaczenia komunikatów, a w aplikacji pojawiają się teksty w "
                 "języku bazowym. Wyjaśnij, co decyduje o tym, czy wersja językowa jest "
                 "osiągalna, i jak przygotować wydanie."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["satelit", "satelick", "podpakiet", "kultur", "język", "jezyk", "locale"],
                 ["katalog", "folder", "podkatalog", "kopiowan", "wyjści", "wyjsci", "dołączan", "dolaczan"],
                 ["nazw", "konwencj", "identyfikator", "kod języka", "kod jezyka", "składni", "skladni"],
                 ["zasob", "resx", "osadzon", "wbudowan", "wbudowanie", "manifest"],
             ]),
             solution=(
                 "Zasoby językowe są wydzielane do SATELICKICH podpakietów, po jednym na KULTURĘ; "
                 "aplikacja musi je DOSTAĆ w katalogu WYJŚCIOWYM obok biblioteki. Jeśli "
                 "tłumaczenia nie są oznaczone do KOPIOWANIA, nie trafiają do wydania i zostaje "
                 "język bazowy. Drugi problem: NAZWA kultury musi być zgodna z KONWENCJĄ "
                 "(identyfikator wg standardu), inaczej system nie dopasuje zasobów. Trzeci: "
                 "zasoby OSADZONE w bibliotece wymagają poprawnego zadeklarowania w manifeście "
                 "pakietu — inaczej nie są publikowane. Praktyka: sprawdzać zawartość pakietu "
                 "przed publikacją, testować na kulturze innej niż domyślna i pilnować, żeby "
                 "aparat tłumaczeń był taki sam dla wszystkich bibliotek, bo mieszanie "
                 "mechanizmów daje teksty „czasem po polsku, czasem po angielsku”."
             ),
             expect="Satelickie podpakiety per kultura i kopiowanie do wyjścia; konwencja nazwy kultury i manifest pakietu.")
]


def fill() -> None:
    register(_T)
