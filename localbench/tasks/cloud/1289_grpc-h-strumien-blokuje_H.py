# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=grpc-h-strumien-blokuje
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""grpc-h-strumien-blokuje — gRPC: strumień blokuje drugi strumień (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='grpc-h-strumien-blokuje', domain='grpc', level=4, tags=["edge", "statyczna"],
             title='gRPC: strumień blokuje drugi strumień (H)',
             prompt='Dwa wywołania RPC na tym samym połączeniu HTTP/2: jedno strumieniuje dane, drugie ma krótki deadline. Krótkie wywołanie nie kończy się w terminie. Dlaczego?',
             max_tokens=900,
             evaluator=must_have([
                 ['multipleksuje', 'jeden kanał', 'jeden kanal', 'współdzielone połączenie', 'wspoldzielone polaczenie'],
                 ['head-of-line', 'blokowan', 'kolejkuje', 'kolejkowan'],
                 ['flow control', 'okno', 'window'],
                 ['max_connection', 'max_concurrent', 'limit', 'jedno polaczenie', 'jedno połączenie'],
             ]),
             solution='HTTP/2 MULTIPLEKSUJE strumienie na jednym połączeniu TCP, ale to nie znaczy, że są niezależne: obowiązuje FLOW CONTROL na poziomie strumienia i POŁĄCZENIA — jeśli jedno strumieniowanie wysyła dużo danych, zużywa okno połączenia i drugi strumień czeka (HEAD-OF-LINE blocking na poziomie przepływności, nie tylko pakietów). Do tego istnieje limit MAX_CONCURRENT_STREAMS i limity po stronie serwera. W gRPC dochodzi współdzielone połączenie: klient trzyma JEDEN kanał HTTP/2 dla wszystkich wywołań, więc duży transfer potrafi zablokować drobne RPC. Rozwiązania: osobny kanał (osobne połączenie TCP) dla ruchu masowego, okna flow control dopasowane do profilu, throttling po stronie nadawcy albo przeniesienie dużych danych poza RPC (np. podpisany URL do obiektu). Deadline po stronie klienta nie przyspieszy transmisji — tylko przerwie oczekiwanie.',
             expect='HTTP/2 multipleksuje strumienie, ale flow control i limity połączenia powodują blokowanie: duży transfer zużywa okno. Rozwiązanie: osobny kanał dla ruchu masowego, throttling, duże dane poza RPC.')
]


def fill() -> None:
    register(_T)
