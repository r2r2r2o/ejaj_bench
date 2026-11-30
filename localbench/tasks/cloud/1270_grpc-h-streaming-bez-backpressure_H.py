# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=grpc-h-streaming-bez-backpressure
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
"""grpc-h-streaming-bez-backpressure — gRPC: strumień, który zapchał serwer (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="grpc-h-streaming-bez-backpressure", domain="grpc",
             level=4, tags=["edge", "statyczna"],
             title="gRPC: strumień, który zapchał serwer (H)",
             prompt=(
                 "Metoda serwerowa strumieniuje 2 mln rekordów po kilkaset bajtów. Klient "
                 "przetwarza je wolno — po kilka tysięcy na sekundę. Po kilku minutach serwer "
                 "kończy się pamięcią, a klient nie zgłasza błędu. Limit rozmiaru komunikatu "
                 "jest podniesiony. Co poszło nie tak?"
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["backpressure", "back-pressure", "napływ", "naplyw", "tempo", "wolniejsz"],
                 ["bufor", "kolejk", "kolejkow", "kolejkowan", "ramk"],
                 ["flow control", "flow-control", "okno", "window", "http/2", "http2"],
                 ["producent", "wysyła", "wysyla", "nie czeka", "bez czekania", "nie pyt"],
                 ["paginacj", "paginacja", "partiami", "porcj", "pull", "żąda", "zada"],
             ]),
             solution=(
                 "Serwer wysyła szybciej, niż klient odbiera, i gromadzi różnicę w BUFORZE "
                 "(KOLEJCE) po swojej stronie. HTTP/2 ma mechanizm FLOW CONTROL na poziomie "
                 "strumienia i połączenia, ale jego OKNO bywa duże, a biblioteki domyślnie "
                 "kolejkują wiadomości w pamięci aplikacji — więc zanim zadziała ograniczenie "
                 "transportu, serwer zdąży nazbierać miliony rekordów. To brak BACKPRESSURE: "
                 "nadawca (PRODUCENT) nie dostosowuje tempa do odbiorcy, bo nikt go o to nie "
                 "poprosił. Rozwiązania: (1) komunikacja typu PULL — klient ŻĄDA kolejnych "
                 "PARTII (PAGINACJA albo strumień dwukierunkowy, w którym klient wysyła "
                 "potwierdzenie „dawaj następne”), (2) zmniejszyć okno flow control i rozmiar "
                 "kolejki w bibliotece tak, by ograniczenie działało realnie, (3) przetwarzanie "
                 "PO STRONIE SERWERA strumieniowo z ograniczonym buforem (kanał o pojemności "
                 "kilkudziesięciu elementów) i blokowanie producenta, gdy bufor pełny, "
                 "(4) wysyłać PORCJAMI z jawnym rozmiarem i czekać na ACK. Podstawowa zasada: "
                 "strumieniowanie nie zwalnia z myślenia o TEMPIE; jeśli odbiorca bywa "
                 "WOLNIEJSZY, nadawca musi mieć sposób, żeby to zauważyć. Sam podniesiony limit "
                 "rozmiaru komunikatu nie ma z tym nic wspólnego — każda pojedyncza wiadomość "
                 "mieściła się w limicie."
             ),
             expect="""Brak backpressure: serwer kolejkuje w pamięci. Potrzebny pull/paginacja lub ograniczony bufor i blokowanie producenta.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: flow control, flow-control, okno, window, http/2, http2.""")
]


def fill() -> None:
    register(_T)
