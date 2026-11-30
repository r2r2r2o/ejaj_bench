# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pbi-u-model-pod-rozwoj
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=web_api_formaty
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
"""pbi-u-model-pod-rozwoj — Power BI: model rozrasta się i przestaje być przewidywalny

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="pbi-u-model-pod-rozwoj", domain="powerbi", level=6,
             tags=["statyczna"],
             title="Power BI: model rozrasta się i przestaje być przewidywalny",
             prompt=(
                 "Zespół utrzymuje model od dwóch lat; liczba tabel i miar rośnie, nikt nie "
                 "wie, która miara jest aktualna, a zmiany psują raporty. Opisz zasady "
                 "utrzymania modelu w czasie."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["nazewnictw", "konwencj", "nazw", "spis", "katalog", "słownik", "slownik"],
                 ["wersjonowan", "histori", "zmian", "kontrol", "repozytori", "git", "wydan"],
                 ["test", "sprawdzen", "regresj", "porównan", "porownan", "wynik", "walidacj"],
                 ["właściciel", "wlasciciel", "odpowiedzialn", "zatwierdz", "przegląd", "przeglad", "proces"],
                 ["usuwan", "nieużywan", "nieuzywan", "zbędn", "zbedn", "archiwiz", "porz", "sprząt", "sprzat"],
             ]),
             solution=(
                 "Cztery filary. (1) NAZEWNICTWO i KATALOG: jedna KONWENCJA nazw tabel i miar, "
                 "SPIS/SŁOWNIK z opisem znaczenia, właścicielem i statusem — bez tego model staje "
                 "się nieczytelny niezależnie od jakości technicznej. (2) WERSJONOWANIE i HISTORIA "
                 "ZMIAN w repozytorium, publikacja przez proces, a nie „zapisz i wyślij”. (3) "
                 "TESTY: zestaw sprawdzeń REGRESJI na ustalonych danych — po każdej zmianie "
                 "PORÓWNANIE kluczowych WYNIKÓW z wzorcem; to jedyny sposób, by zauważyć, że "
                 "poprawka zepsuła inny raport. (4) PROCES: WŁAŚCICIEL modelu, PRZEGLĄD zmian i "
                 "ZATWIERDZANIE, regularne SPRZĄTANIE — USUWANIE miar NIEUŻYWANYCH (mierzone "
                 "faktycznym użyciem) i ARCHIWIZACJA starego. Zasada: model to produkt, nie "
                 "skrypt — im dłużej żyje, tym bardziej liczy się porządek, a nie spryt."
             ),
             expect="Konwencja nazw i słownik metryk, wersjonowanie, testy regresji, właściciel i sprzątanie nieużywanych.")
]


def fill() -> None:
    register(_T)
