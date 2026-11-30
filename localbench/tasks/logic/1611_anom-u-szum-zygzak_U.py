# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=anom-u-szum-zygzak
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
"""anom-u-szum-zygzak — Anomalie: skok, którego nie ma w danych (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="anom-u-szum-zygzak", domain="anomalie", level=6,
             tags=["edge"],
             title="Anomalie: skok, którego nie ma w danych (U)",
             prompt=(
                 "Szereg pomiarów: 10,0; 10,1; 14,8; 10,2; 10,1; 10,3; 10,2. Jedna wartość "
                 "odstaje. Naiwne rozwiązanie wyrzuca ją jako błąd pomiaru. Wyjaśnij, dlaczego "
                 "to może być zła decyzja, jak odróżnić pojedynczy skok od prawdziwego zdarzenia, "
                 "i co zrobić, gdy takie wartości powtarzają się w seriach."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["szum", "zakłóc", "zakloc", "artefakt", "błędem pomiaru", "bledem pomiaru"],
                 ["prawdziw", "rzeczywist", "zdarzen", "impuls", "iskrzen", "przepięc", "przepiec"],
                 ["kontekst", "domen", "dziedzin", "sens fizyczn", "sens"] ,
                 ["hampel", "median", "odporn", "robust", "filtr"],
                 ["nie usuwa", "nie usuwaj", "nie wyrzuc", "zachowaj", "adnotacj", "zbadaj"],
             ]),
             solution=(
                 "Wyrzucenie wartości 14,8 „bo odstaje” jest ryzykowne: POJEDYNCZY skok może "
                 "być (a) SZUMEM czy ZAKŁÓCENIEM, ale też (b) prawdziwym, krótkim ZDARZENIEM "
                 "(iskrzenie, impuls, chwilowy przeciążenie). Same dane nie rozstrzygają tego "
                 "bez KONTEKSTU — liczby nie wiedzą, czy mierzą temperaturę pokoju, czy prąd "
                 "silnika. Rozróżnienie: skok izolowany, po którym seria wraca do poziomu, to "
                 "najczęściej artefakt; prawdziwe zdarzenie zostawia ślad w SENSIE domenowym "
                 "(kolejne pomiary też drgną) i bywa, że powtarza się w SERII kolejnych próbek "
                 "albo w innych kanałach. Postępowanie: NIE USUWAJ po cichu — ZBADaj, "
                 "SPRAWDŹ kontekst i ZACHOWAJ wartość z adnotacją; przy powtarzających się "
                 "skokach w seriach stosuje się model odporny (mediana, filtr Hampela) zamiast "
                 "obcinania punktów, bo usuwanie ich zmienia rozkład i zaniża wariancję."
             ),
             expect="Pojedynczy skok może być szumem albo prawdziwym zdarzeniem — decyduje "
                    "kontekst; nie usuwać po cichu, badać, przy seriach model odporny.")
]


def fill() -> None:
    register(_T)
