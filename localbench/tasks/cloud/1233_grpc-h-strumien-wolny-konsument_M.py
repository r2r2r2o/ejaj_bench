# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=grpc-h-strumien-wolny-konsument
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
"""grpc-h-strumien-wolny-konsument — gRPC: strumień nie nadąża i serwer puchnie

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="grpc-h-strumien-wolny-konsument", domain="grpc", level=3,
             tags=["statyczna"],
             title="gRPC: strumień nie nadąża i serwer puchnie",
             prompt=(
                 "Serwer wysyła strumień danych szybciej, niż klient je przetwarza; pamięć "
                 "procesu rośnie. Wyjaśnij mechanizm kontroli przepływu i co zrobić, jeśli "
                 "nie wystarcza."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["okno", "window", "rozmiar", "bajt", "bufor", "przepustnic", "flow control"],
                 ["potwierdzen", "potwierdze", "ack", "zużyc", "zuzyc", "wolne miejsce", "gotowoś"],
                 ["strumien", "strumień", "stream", "chunk", "porcj"],
                 ["backpressure", "ciśnien", "cisnien", "spowolnij", "nie wysyłaj", "kolejk", "odrzu"],
             ]),
             solution=(
                 "Warstwa transportowa ma OKNO przepływu: nadawca może mieć w locie tylko tyle "
                 "BAJTÓW, na ile odbiorca ogłosił WOLNE MIEJSCE, a jego zwiększanie idzie przez "
                 "POTWIERDZENIA zużycia. Jeśli mimo to pamięć rośnie, problem jest WYŻEJ — w "
                 "aplikacji, która czyta porcję i odkłada ją do własnej KOLEJKI bez ograniczenia. "
                 "Rozwiązania: ograniczyć KOLEJKĘ i przetwarzać porcję zanim poprosi się o "
                 "następną, przenieść przetwarzanie na pulę o stałej liczbie wątków, a przy "
                 "trwale wolniejszym konsumencie — ZMNIEJSZYĆ produkcję (BACKPRESSURE po "
                 "stronie logiki) albo podzielić strumień i ODRZUCIĆ to, co nieaktualne."
             ),
             expect="""Okno przepływu i potwierdzenia; rosnąca kolejka aplikacji wymaga backpressure.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: strumien, strumień, stream, chunk, porcj.""")
]


def fill() -> None:
    register(_T)
