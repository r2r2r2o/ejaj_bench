# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=stat-h-korelacja-nie-przyczynowosc
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""stat-h-korelacja-nie-przyczynowosc — Statystyka: lody i utonięcia (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="stat-h-korelacja-nie-przyczynowosc", domain="statystyka",
             level=4, tags=["edge"],
             title="Statystyka: lody i utonięcia (H)",
             prompt=(
                 "Dane z 10 lat pokazują korelację 0,9 między sprzedażą lodów a liczbą utonięć. "
                 "Gazeta pisze: „lody zwiększają ryzyko utonięcia”. Podaj prawdziwe wyjaśnienie "
                 "i dwa inne mechanizmy, które mogą dawać wysoką korelację bez związku "
                 "przyczynowego."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["temperatur", "temperatura", "upal", "gorąc", "gorac", "ciepł"],
                 ["wspóln", "wspoln", "trzeci", "zmienna zakłócaj", "zmienna zaktocaj",
                  "confounder", "zakłócaj", "zaktocaj"],
                 ["odwrotn", "przyczynowość w drugą", "przyczynowosc w druga", "skutek powoduje"],
                 ["przypadk", "przypadkow", "zbieg", "koincydencj", "próba", "proba"],
                 ["korelacj", "korelacji", "współzmienn", "wspolzmienn"],
             ]),
             solution=(
                 "Prawdziwe wyjaśnienie: jest nim TEMPERATURA — trzecia zmienna, która wpływa i "
                 "na jedno, i na drugie. W upały ludzie kupują lody i chodzą się kąpać, więc oba "
                 "zjawiska rosną razem, choć jedno nie powoduje drugiego. Taka zmienna to "
                 "ZAKŁÓCAJĄCY czynnik (confounder) i właśnie ona odpowiada za KORELACJĘ. Trzy "
                 "inne mechanizmy, które dają wysoką korelację bez przyczynowości: (1) związek "
                 "ODWROTNY — to skutek powoduje domniemaną przyczynę, a nie odwrotnie; (2) "
                 "zmienna pośrednicząca albo łańcuch A → C → B, gdzie korelacja A–B jest "
                 "prawdziwa, ale nie bezpośrednia; (3) PRZYPADEK i zbieg okoliczności, zwłaszcza "
                 "przy małej PRÓBIE albo przy przeszukaniu wielu par zmiennych — wtedy znajdzie "
                 "się coś „istotnego” samo z siebie. Do tego dochodzi selekcja danych: jeśli "
                 "patrzymy tylko na dni z wysoką sprzedażą, widzimy zawężony wycinek. Wniosek: "
                 "KORELACJA mierzy współzmienność, a nie mechanizm; żeby mówić o przyczynie, "
                 "potrzebny jest eksperyment (losowy przydział), a nie obserwacja. Wysoka "
                 "korelacja jest wskazówką, gdzie szukać, nigdy dowodem."
             ),
             expect="""Wspólna przyczyna: temperatura (confounder). Także związek odwrotny, łańcuch, przypadek i selekcja — korelacja ≠ przyczynowość.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: przypadk, przypadkow, zbieg, koincydencj, próba, proba.""")
]


def fill() -> None:
    register(_T)
