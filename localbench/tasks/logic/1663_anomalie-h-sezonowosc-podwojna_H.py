# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=anomalie-h-sezonowosc-podwojna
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
"""anomalie-h-sezonowosc-podwojna — Anomalie: dwie sezonowości naraz (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='anomalie-h-sezonowosc-podwojna', domain='anomalie', level=4, tags=["edge"],
             title='Anomalie: dwie sezonowości naraz (H)',
             prompt='Detektor progowy zgłasza skok co tydzień i co miesiąc, ale po usunięciu trendu alarmy nie znikają. Co przeoczono i jak to modelować?',
             max_tokens=900,
             evaluator=must_have([
                 ['tygodniowa i miesięczna', 'tygodniowa i miesieczna', 'dwie sezonowości', 'dwie sezonowosci'],
                 ['stl', 'cechami kalendarzowymi', 'reszta', 'resztach'],
                 ['sezonow', 'okres', 'cykl'],
                 ['dwie', 'dwóch', 'obu', 'kilka sezonowości', 'kilku sezonow'],
             ]),
             solution='W danych są DWIE (albo więcej) SEZONOWOŚCI NARAZ: TYGODNIOWA i MIESIĘCZNA (a przy danych godzinowych także dobowa). Usunięcie samego trendu nie usuwa cykliczności, więc detektor dalej widzi „skoki” — tyle że są to normalne wahania cyklu, nie anomalie. Modelowanie: rozkład na składniki (trend + sezonowość tygodniowa + sezonowość miesięczna + reszta), np. STL albo regresja z cechami cyklicznymi (dzień tygodnia, dzień miesiąca, ewentualnie harmoniczne sin/cos). Dopiero RESZTA (obserwacja − trend − sezonowości) jest podstawą progu. Dodatkowa pułapka: tydzień i miesiąc nie są wielokrotnościami, więc proste „wyrównanie co 7 dni” rozjeżdża się z kalendarzem — trzeba używać cech kalendarzowych. Inna pułapka: anomalia może być w SAMEJ sezonowości (np. zmiana wzorca tygodniowego po wdrożeniu) — wtedy trzeba porównywać profil sezonowy między okresami.',
             expect='Są dwie sezonowości (tygodniowa i miesięczna) — sam trend tego nie usuwa. Rozłóż szereg na trend + oba cykle (STL lub cechy kalendarzowe) i proguj na resztach.')
]


def fill() -> None:
    register(_T)
