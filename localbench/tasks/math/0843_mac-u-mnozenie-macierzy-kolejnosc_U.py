# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mac-u-mnozenie-macierzy-kolejnosc
# verifier_kind=consistency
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
"""mac-u-mnozenie-macierzy-kolejnosc — Macierze: kolejność mnożenia zmienia koszt tysiąckrotnie (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="mac-u-mnozenie-macierzy-kolejnosc", domain="macierze", level=6,
             tags=["edge"],
             title="Macierze: kolejność mnożenia zmienia koszt tysiąckrotnie (U)",
             prompt=(
                 "Trzeba pomnożyć łańcuch macierzy o wymiarach 10×1000, 1000×5, 5×500. Ktoś mnoży "
                 "od lewej, ktoś inny od prawej, a wyniki są identyczne co do wartości, ale czasy "
                 "różnią się dramatycznie. Wyjaśnij, skąd ta różnica, policz oba koszty i podaj "
                 "zasadę wyboru kolejności."
             ),
             max_tokens=1200,
             evaluator=must_have([
                 ["łączn", "laczn", "asocjac", "przemienn", "kolejność nie zmienia wyniku",
                  "kolejnosc nie zmienia wyniku", "wynik ten sam"],
                 ["50 000", "50000", "5·10^4", "50 tys"],
                 ["2 500 000", "2500000", "2,5 mln", "2.5 mln", "500 000", "500000", "5·10^5",
                  "5 000 000", "5000 000"],
                 ["koszt", "liczbę mnożeń", "liczbe mnozen", "operacj", "złożonoś", "zlozonos"],
                 ["najmniejsz", "najmniejszych", "najwęższ", "najweższ", "wymiar", "najpierw", "plan"],
             ]),
             solution=(
                 "Mnożenie macierzy jest ŁĄCZNE, ale NIE jest PRZEMIENNE — kolejność mnożenia nie "
                 "zmienia WYNIKU, natomiast zmienia liczbę operacji. Koszt iloczynu `p×q · q×r` to "
                 "`p·q·r` mnożeń. Od lewej: `(A·B)` to 10·1000·5 = 50 000, a iloczyn 10×5 razy "
                 "macierz 5×500 to 10·5·500 = 25 000 — razem 75 000. Od prawej: `(B·C)` to "
                 "1000·5·500 = 2 500 000, a potem 10·1000·500 = 5 000 000 — razem 7 500 000, czyli "
                 "sto razy więcej niż 75 000. Reguła: w każdym kroku wybierać iloczyn, który wymaga "
                 "NAJMNIEJSZEJ liczby operacji — zwykle ten, gdzie WYMIAR wewnętrzny jest "
                 "największy, a wynikowy najmniejszy; formalnie problem optymalnej parentetyzacji "
                 "rozwiązuje programowanie dynamiczne (macierzowy łańcuch). Uwaga na pułapkę: "
                 "„najpierw najmniejszy wynik” nie zawsze wygrywa — trzeba policzyć sumę, a nie "
                 "patrzeć na jeden krok."
             ),
             expect="Łączność bez przemienności — wynik ten sam, koszt inny; 75 000 vs 7 500 000 "
                    "mnożeń; zasada minimalnego kosztu (programowanie dynamiczne).")
]


def fill() -> None:
    register(_T)
