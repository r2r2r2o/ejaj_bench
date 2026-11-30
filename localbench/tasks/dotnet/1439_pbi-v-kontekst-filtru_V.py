# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pbi-v-kontekst-filtru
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
"""pbi-v-kontekst-filtru — Power BI: miara z filtrem zwraca błędne wartości po zmianie wizualizacji

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key="pbi-v-kontekst-filtru", domain="powerbi", level=5,
             tags=["statyczna"],
             title="Power BI: miara z filtrem zwraca błędne wartości po zmianie wizualizacji",
             prompt=(
                 "Miara z jawnie nałożonym filtrem działa w jednej wizualizacji, a w innej daje "
                 "błędne liczby. Wyjaśnij, jak kontekst wpływa na wynik i jak pisać miary "
                 "odporne na zmianę układu."
             ),
             max_tokens=650,
             # F0520: CALCULATE NADPISUJE filtr zewnętrzny na tej samej kolumnie
             # (nie dokłada); KEEPFILTERS daje przecięcie. Inne kolumny zostają.
             evaluator=reject_specific_claim(must_have([
                 ["kontekst filtru", "kontekst", "filtrowan", "filtr", "nakład", "naklad", "zawęż"],
                 ["nadpis", "zastępuj", "zastepuj", "overwrite", "zamiast zewnętrznego", "zamiast zewnetrznego"],
                 ["keepfilters", "keep filters", "przecięc", "przeciec", "intersection", "część wspóln", "czesc wspoln"],
                 ["wiersz", "kategoria", "podział", "podzial", "grupowan", "poziom", "innej kolumn", "drugiej kolumn"],
             ]), ["zawsze nakłada", "zawsze naklada", "zawsze dokłada", "zawsze doklada",
                   "zawsze się nakłada", "zawsze sie naklada", "nigdy nie nadpisuje",
                   "nigdy nie zastępuje", "nigdy nie zastepuje"]),
             solution=(
                 "Miara liczy się w KONTEKŚCIE FILTRÓW danej wizualizacji: filtru zewnętrznego, "
                 "podziału na osi i poziomu grupowania. Filtr jawny w CALCULATE na TEJ SAMEJ "
                 "KOLUMNIE co filtr zewnętrzny NADPISUJE go (overwrite) — nie dokłada się; "
                 "dopiero KEEPFILTERS daje PRZECIĘCIE (intersection) obu. Filtry z INNYCH "
                 "KOLUMN zostają, więc wynik zależy od tego, jak podzielona jest wizualizacja: "
                 "ta sama miara daje inną liczbę w tabeli, na wykresie i w karcie. Odporność: "
                 "jawnie usuwać albo zachowywać wybrane części kontekstu zależnie od tego, "
                 "czy miara ma być globalna, czy reagować na oś — niezmienność globalna nie "
                 "jest wymogiem każdej miary."
             ),
             expect="""Kontekst filtru nakłada się na filtr w formule; czyścić kontekst jawnie, żeby wynik był niezależny od osi.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: nadpis, zastępuj, zastepuj, overwrite, zamiast zewnętrznego, zamiast zewnetrznego, keepfilters, keep filters, przecięc, przeciec, intersection, część wspóln, czesc wspoln, wiersz, kategoria, podział, podzial, grupowan, poziom, innej kolumn, drugiej kolumn.""")
]


def fill() -> None:
    register(_T)
