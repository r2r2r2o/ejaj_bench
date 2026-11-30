# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=anom-u-dane-ktorych-nikt-nie-zmierzyl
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
"""anom-u-dane-ktorych-nikt-nie-zmierzyl — Anomalie: awaria w danych, której nikt nie mierzył (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="anom-u-dane-ktorych-nikt-nie-zmierzyl", domain="anomalie",
             level=6,
             title="Anomalie: awaria w danych, której nikt nie mierzył (U)",
             prompt=(
                 "Zespół monitoruje 40 metryk i żadna nie wyszła poza normę, a klienci masowo "
                 "zgłaszają, że nie widzą swoich zamówień. System nie ma metryki „zamówienie "
                 "widoczne dla klienta”. Jak podejść do problemu, żeby znaleźć przyczynę, i "
                 "dlaczego brak anomalii nie jest dowodem zdrowia?"
             ),
             max_tokens=1100,
             evaluator=must_have([
                 ["nie mierzy", "nie mierzony", "nie ma metryki", "brak metryki", "poza zasięgiem",
                  "ślepa plam", "slepa plam"],
                 ["z zewnątrz", "zewnętrzn", "zewnetrzn", "klienta", "użytkownika", "syntetyczn"],
                 ["end-to-end", "end to end", "cała ścieżk", "cala sciezk", "przepływ", "przeplyw"],
                 ["złot", "zlot", "canary", "sonda", "black box", "czarną skrzynk"],
                 ["uważ", "domysł", "hipotez", "najpierw", "zmierzyć", "zmierzyc", "dodać metrykę",
                  "dodac metryke"],
             ]),
             solution=(
                 "Brak anomalii oznacza tylko, że nic nie wyszło poza zasięg TEGO, co mierzysz "
                 "— a objaw dotyczy rzeczy, której NIE MA METRYKI (widoczność zamówienia u "
                 "klienta). Metryki wewnętrzne (CPU, baza, kolejki) patrzą na zasoby, nie na "
                 "PRZEPŁYW end-to-end z perspektywy klienta; awaria może być „cicha”: dane "
                 "zapisane, ale nie odczytane, filtr, uprawnienia, cache zwracający pustą listę. "
                 "Podejście: (1) zacząć od objawu i iść Z ZEWNĄTRZ do środka — sprawdzić to, co "
                 "widzi KLIENT (odpytać API jak klient, zalogować się jak użytkownik), a nie to, "
                 "co pokazują dashboardy; (2) odtworzyć ścieżkę end-to-end dla konkretnego, "
                 "zgłoszonego przypadku i zobaczyć, na którym etapie dane znikają (zapis, "
                 "odczyt, autoryzacja, odpowiedź); (3) dodać brakującą obserwację — test "
                 "SYNTETYCZNY (ZŁOTY SYGNAŁ, sonda, canary co minutę sprawdzająca, czy "
                 "zamówienie jest widoczne) — bo monitorowanie powinno mierzyć CEL, a nie tylko "
                 "składniki; (4) hipotezy stawiać po zebraniu danych, nie zamiast. Wniosek "
                 "ogólny: monitoring pokrywa to, co przewidzieliśmy, a awarie zdarzają się w "
                 "tym, czego nie przewidzieliśmy — dlatego potrzebne są testy z perspektywy "
                 "użytkownika i metryki celów (SLO), obok metryk zasobów."
             ),
             expect="""Objaw poza zakresem metryk; badać z zewnątrz (jak klient), ścieżkę end-to-end i dodać sondę syntetyczną; brak anomalii ≠ zdrowie.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: nie mierzy, nie mierzony, nie ma metryki, brak metryki, poza zasięgiem, ślepa plam, slepa plam, złot, zlot, canary, sonda, black box, czarną skrzynk, uważ, domysł, hipotez, najpierw, zmierzyć, zmierzyc, dodać metrykę, dodac metryke.""")
]


def fill() -> None:
    register(_T)
