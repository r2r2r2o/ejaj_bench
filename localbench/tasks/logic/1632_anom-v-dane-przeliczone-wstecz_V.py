# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=anom-v-dane-przeliczone-wstecz
# verifier_kind=abstention
# execution_requirement=none
# capability_group=logika_rozumowanie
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
"""anom-v-dane-przeliczone-wstecz — Anomalie: dane przeliczane wstecz fałszują wykrywanie (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="anom-v-dane-przeliczone-wstecz", domain="anomalie",
             level=5,
             title="Anomalie: dane przeliczane wstecz fałszują wykrywanie (V)",
             prompt=(
                 "Detektor anomalii działa na szeregu godzinowym pobieranym z hurtowni. Po "
                 "każdym przeliczeniu raportów hurtownia nadpisuje CAŁĄ historię skorygowanymi "
                 "wartościami (backfill). Detektor zgłasza dużo fałszywych alarmów w okolicach "
                 "granicy dnia i po każdym przeliczeniu. Model się nie zmienia. Co jest źle?"
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["uzupełnien", "uzupelnien", "przelicz", "nadpis"],
                 ["wersj", "migawk", "snapshot", "as-of", "jaka wersja"],
                 ["porównuj", "porownuj", "porównanie", "porownanie", "do poprzedni", "do poprzedni"],
                 ["przy granicy", "na granicy", "Granicy DNIA", "granicy dnia", "stref czasow"],
                 ["niezmienn", "niezmien", "zamro", "punkt odniesienia", "punkt odniesienia",
                  "stabiln"],
             ]),
             solution=(
                 "Detektor porównuje kolejne punkty szeregu, ale szereg się ZMIENIA pod nim — "
                 "HURTOWNIA NADPISUJE historię (backfill), więc „poprzednia wartość” jest inna "
                 "niż ta, którą detektor widział ostatnio. Przy każdym przeliczeniu raportów "
                 "powstaje sztuczny skok dokładnie tam, gdzie dane uzupełniono, a przy GRANICY "
                 "DNIA dane są najbardziej niekompletne (spóźnione zdarzenia, strefy czasowe, "
                 "ostatnie godziny), więc korekty są największe. Model jest bez winy — zmienia "
                 "się to, na czym pracuje. Poprawki wymagają myślenia o WERSJACH danych: "
                 "(1) zapisywać wraz z każdym punktem WERSJĘ (identyfikator przeliczenia, "
                 "znacznik zapisu, epoch) i liczyć anomalię między punktami z TEJ SAMEJ wersji; "
                 "(2) trzymać punkt ODNIESIENIA zamrożony — model powinien porównywać do "
                 "NIEWZGLĘDNIEJ historii, a BACKFILL nie może zmieniać danych użytych do "
                 "porównania; (3) wykrywać, że dana przyszła, a nie że się zmieniła — czyli "
                 "anomalia to zdarzenie w strumieniu, nie różnica między dwoma odczytami "
                 "hurtowni; (4) w razie potrzeby liczyć na MIGAWCE (snapshot) i porównywać "
                 "poziomy, a nie kolejne punkty. Wniosek ogólny: detektor wymaga STABILNEGO "
                 "punktu odniesienia; dane, które się przeliczają przy każdym raporcie, nadają "
                 "się do analizy, ale nie do porównań „poprzednio/teraz”."
             ),
             expect="""Hurtownia nadpisuje historię; detektor musi być wersjowany/as-of i mieć zamrożony punkt odniesienia, nie porównywać zmiennych punktów.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: porównuj, porownuj, porównanie, porownanie, do poprzedni, do poprzedni, przy granicy, na granicy, Granicy DNIA, granicy dnia, stref czasow.""")
]


def fill() -> None:
    register(_T)
