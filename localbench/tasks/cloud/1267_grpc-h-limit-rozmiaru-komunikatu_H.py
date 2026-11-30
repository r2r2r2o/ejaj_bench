# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=grpc-h-limit-rozmiaru-komunikatu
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
"""grpc-h-limit-rozmiaru-komunikatu — gRPC: 5 MB odpowiedzi i RESOURCE_EXHAUSTED (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="grpc-h-limit-rozmiaru-komunikatu", domain="grpc",
             level=4, tags=["edge", "statyczna"],
             title="gRPC: 5 MB odpowiedzi i RESOURCE_EXHAUSTED (H)",
             prompt=(
                 "Metoda gRPC zwraca listę pozycji. Dla małego zestawu danych działa, przy "
                 "pełnym katalogu kończy się błędem `RESOURCE_EXHAUSTED`. Serwer nie raportuje "
                 "przekroczenia pamięci ani limitu czasu. Co blokuje odpowiedź i jak to naprawić?"
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["4 mib", "4mb", "4 mb", "4194304", "cztery megabajty", "domyśln", "domysln"],
                 ["max_receive_message_length", "maxreceive", "rozmiar komunikatu", "message size",
                  "rozmiar wiadomości", "rozmiar wiadomosci"],
                 ["strumieniow", "streaming", "stream", "paginacj", "chunk"],
                 ["serializ", "protobuf", "bajt"],
                 ["klient", "kanał", "kanal", "channel"],
             ]),
             solution=("Sprawdź szczegóły RESOURCE_EXHAUSTED: możliwy jest limit rozmiaru "
                       "pojedynczej odpowiedzi protobuf. W C-core 1.76 domyślny limit odbioru to 4 MiB, "
                       "a wysyłanie domyślnie nie ma określonego limitu. Dużą odpowiedź odbiera klient, "
                       "więc sprawdź jego grpc.max_receive_message_length i ewentualny jawny limit "
                       "wysyłania serwera; limit odbioru serwera dotyczy żądania. Opcje i wartości zależą "
                       "od implementacji. Zamiast jednego dużego komunikatu rozważ paginację lub "
                       "strumieniowanie mniejszych komunikatów i koszty pamięci."),
             expect="""Zweryfikuj komunikat błędu; dla dużej odpowiedzi sprawdź limit odbioru klienta i ewentualny limit wysyłania serwera; paginacja lub streaming.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: 4 mib, 4mb, 4 mb, 4194304, cztery megabajty, domyśln, domysln, max_receive_message_length, maxreceive, rozmiar komunikatu, message size, rozmiar wiadomości, rozmiar wiadomosci, serializ, protobuf, bajt.""")
]


def fill() -> None:
    register(_T)
