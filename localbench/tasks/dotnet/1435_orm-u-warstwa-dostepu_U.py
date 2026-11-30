# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=orm-u-warstwa-dostepu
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
"""orm-u-warstwa-dostepu — ORM: zapytania rozsiane po całej aplikacji

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="orm-u-warstwa-dostepu", domain="orm", level=6,
             tags=["statyczna"],
             title="ORM: zapytania rozsiane po całej aplikacji",
             prompt=(
                 "Zapytania do bazy są budowane w kontrolerach, widokach i usługach, a reguły "
                 "dostępu powtarzają się nierówno. Opisz strukturę warstwy dostępu do danych i "
                 "sposób egzekwowania reguł."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["repozytori", "warstwa dostępu", "bram", "brama", "kontrakt", "usług", "uslug"],
                 ["jedno miejsce", "jednym miejscu", "centraln", "wspóln", "wspoln", "skupion", "zebra"],
                 ["ograniczen", "uprawnie", "warunek dostępu", "filtr uprawnien", "zakres dzierzawcy"],
                 ["atrap", "mock", "bez bazy", "izolacj"],
                 ["zapytań", "zapytan", "sql", "generowan", "optymalizacj", "plan", "wydajnośc", "wydajnosc"],
             ]),
             solution=(
                 "Struktura: KONTRAKT dostępu (REPOZYTORIUM/ BRAMA/ USŁUGA) w jednym miejscu dla "
                 "każdego obszaru danych, a warstwy wyżej nie budują zapytań same. Zysk: REGUŁY "
                 "(filtr uprawnień, zakres dzierżawcy, warunki biznesowe) są w JEDNYM miejscu i "
                 "trudno je ominąć, zapytania można OPTYMALIZOWAĆ i mierzyć PLAN, a TESTY "
                 "podstawiają ATRAPĘ i nie potrzebują bazy. Zagrożenia: warstwa staje się "
                 "„boskim obiektem” z setką metod — dzielić według obszarów zastosowania, nie "
                 "według tabel; wyciekanie typów trwałości do warstw wyższych — zwracać modele "
                 "odczytu; oraz pokusa omijania jej „bo tu wygodniej”, na którą lekarstwem jest "
                 "konwencja i przegląd. Reguły bezpieczeństwa najlepiej egzekwować DWA razy: w "
                 "warstwie (czytelnie) i w bazie (twardo), bo aplikacja nie jest jedynym klientem."
             ),
             expect="""Kontrakt dostępu w jednym miejscu, reguły scentralizowane, testy na atrapach; dzielić po zastosowaniu, nie tabeli.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: ograniczen, uprawnie, warunek dostępu, filtr uprawnien, zakres dzierzawcy, zapytań, zapytan, sql, generowan, optymalizacj, plan, wydajnośc, wydajnosc.""")
]


def fill() -> None:
    register(_T)
