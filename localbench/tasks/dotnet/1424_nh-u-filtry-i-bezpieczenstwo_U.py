# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=nh-u-filtry-i-bezpieczenstwo
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=bazy_orm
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
"""nh-u-filtry-i-bezpieczenstwo — NHibernate: zapytanie zbudowane ze sklejania tekstu

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="nh-u-filtry-i-bezpieczenstwo", domain="nhibernate", level=6,
             tags=["statyczna"],
             title="NHibernate: zapytanie zbudowane ze sklejania tekstu",
             prompt=(
                 "Warunki zapytania są budowane przez sklejanie tekstu z danymi od użytkownika, "
                 "a nazwy kolumn pochodzą z parametrów żądania. Opisz wynikające zagrożenia i "
                 "sposób budowania zapytań w tej warstwie."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["wstrzykni", "wstrzykniec", "iniekcj", "sql injection", "wstawien", "podstawien", "dane użytkownika", "dane uzytkownika"],
                 ["parametr", "parametryz", "wiązan", "wiazan", "placehold", "wartość podstawian", "wartosc podstawian"],
                 ["nazw kolumn", "identyfikator", "nie da się sparametryzować", "nie da sie sparametryzowac", "lista dozwolon", "biał", "bial"],
                 ["uprawnie", "ogranicz", "widok", "kontrol", "walidacj", "dozwolon", "whitelist"],
                 ["plan", "podręczn", "podreczn", "cache", "zapytanie przygotowan", "przygotowan", "powtarzaln"],
             ]),
             solution=(
                 "Sklejanie tekstu z DANYMI UŻYTKOWNIKA to WSTRZYNIĘCIE kodu do zapytania — "
                 "najprostsza droga do wycieku całej bazy. Wartości przekazuje się wyłącznie jako "
                 "PARAMETRY (WIĄZANE), nigdy przez wstawienie do tekstu. Druga, trudniejsza "
                 "sprawa: NAZW KOLUMN i kierunku sortowania nie da się sparametryzować jak "
                 "wartości — trzeba je ograniczyć do LISTY DOZWOLONYCH (białej listy) "
                 "zdefiniowanej w kodzie, a nie przyjmować z żądania. Dodatkowe warstwy: "
                 "UPRAWNIENIA konta bazy ograniczone do potrzebnych operacji, WIDOKI zamiast "
                 "bezpośredniego dostępu do tabel oraz WALIDACJA wejścia. Korzyść uboczna: "
                 "zapytania PARAMETRYZOWANE bywają przygotowywane raz i używane wielokrotnie, "
                 "więc zyskują na CACHE planu — bezpieczeństwo i wydajność idą tu razem. Trzeba "
                 "też pamiętać, że dane z bazy nie są „bezpieczne” w warstwie widoku — to osobna "
                 "historia."
             ),
             expect="""Wstrzyknięcie przez sklejanie; parametry dla wartości, biała lista dla nazw kolumn, uprawnienia i widoki.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: plan, podręczn, podreczn, cache, zapytanie przygotowan, przygotowan, powtarzaln.""")
]


def fill() -> None:
    register(_T)
