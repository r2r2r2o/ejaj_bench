# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=grpc-v-deadline-przez-posrednika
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
"""grpc-v-deadline-przez-posrednika — gRPC: termin nie jest przekazywany dalej (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='grpc-v-deadline-przez-posrednika', domain='grpc',
             level=5,
             tags=['statyczna'],
             title='gRPC: termin nie jest przekazywany dalej (V)',
             prompt='Klient ustawia termin żądania, ale usługa pośrednia czeka dłużej, niż klient czeka. Klient dostaje błąd, a serwer kończy pracę bez odbiorcy. Co jest nie tak?',
             max_tokens=950,
             evaluator=must_have([
                 ['deadline', 'termin'],
                 ['propagacj', 'przekaz', 'przekazuj', 'przekazania'],
                 ['kontekst', 'context'],
                 ['anulow', 'cancel', 'przerwan'],
             ]),
             solution='Termin (DEADLINE) jest częścią KONTEKSTU wywołania i musi być PRZEKAZANY do kolejnych wywołań. Jeśli usługa pośrednia tworzy nowy kontekst bez terminu, jej wywołanie do zaplecza nie ma ograniczenia i trwa dłużej niż czeka klient — ten dostaje błąd przekroczenia, a zaplecze pracuje dalej bez odbiorcy, marnując zasoby. Poprawnie: przekazywać kontekst przychodzący (albo jego termin) do wywołań wychodzących, wtedy ANULOWANIE i przekroczenie terminu rozchodzą się po całym łańcuchu. Drugi błąd to ignorowanie sygnału anulowania w długich pętlach — trzeba sprawdzać stan kontekstu. Termin powinien być krótszy po każdej stronie, żeby zapas czasu wystarczył na odpowiedź.',
             expect="""Termin (DEADLINE) jest częścią KONTEKSTU wywołania i musi być PRZEKAZANY do kolejnych wywołań.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: anulow, cancel, przerwan.""")
]


def fill() -> None:
    register(_T)
