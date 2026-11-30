# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=grpc-u-ponowienia-bezpieczne
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=infra_chmura_devops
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
"""grpc-u-ponowienia-bezpieczne — gRPC: ponawianie, które psuje dane

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="grpc-u-ponowienia-bezpieczne", domain="grpc", level=6,
             tags=["statyczna"],
             title="gRPC: ponawianie, które psuje dane",
             prompt=(
                 "Klient ma ponawiać wywołania po błędach przejściowych, ale część operacji nie "
                 "wolno powtórzyć. Opisz reguły bezpiecznego ponawiania i miejsca, w których "
                 "ponowienie po cichu psuje dane."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["idempotentn", "idempotencj", "klucz", "identyfikator", "żądania", "zadania"],
                 ["kod", "status", "przejściow", "przejsciow", "niedostępn", "niedostepn", "wyczerpan"],
                 ["termin", "deadline", "budżet", "czas", "backoff", "wykładnicz", "wykladnicz", "jitter"],
                 ["koszt", "skutek", "zapisa", "zaksięgow", "zaksiengow", "przelew", "płatnoś", "platnos"],
                 ["deduplikacj", "wykryj", "wykrywanie", "powtórzon", "powtorzon", "okno", "okres"],
             ]),
             solution=(
                 "Ponawiać wolno tylko to, co jest IDEMPOTENTNE albo ma IDENTYFIKATOR ŻĄDANIA "
                 "służący do DEDUPLIKACJI. Reguły: (1) ponawiać wyłącznie KODY PRZEJŚCIOWE "
                 "(niedostępna usługa, wyczerpane zasoby, przekroczony TERMIN), nigdy "
                 "nieprawidłowy argument czy brak uprawnień; (2) pilnować TERMINU — ponowienie "
                 "nie może wyjść poza CAŁKOWITY BUDŻET czasu klienta, inaczej mnoży pracę bez "
                 "szansy na odpowiedź; (3) BACKOFF wykładniczy z JITTEREM i limitem prób. Gdzie "
                 "ponowienie psuje dane: operacje ze SKUTKIEM pieniężnym i licznikowe — "
                 "PRZELEW, PŁATNOŚĆ, ZAKSIĘGOWANIE, ZMNIEJSZENIE STANU. Tu ponowienie bez "
                 "DEDUPLIKACJI wykonuje operację dwa razy, a klient widzi jeden błąd. Dlatego "
                 "każde żądanie dostaje identyfikator, a serwer w OKNIE czasu pamięta, że taki "
                 "identyfikator już obsłużył, i zwraca ten sam wynik zamiast wykonywać pracę "
                 "ponownie."
             ),
             expect="""Ponawiać tylko kody przejściowe w ramach budżetu czasu; operacje ze skutkiem wymagają klucza i deduplikacji.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: koszt, skutek, zapisa, zaksięgow, zaksiengow, przelew, płatnoś, platnos.""")
]


def fill() -> None:
    register(_T)
