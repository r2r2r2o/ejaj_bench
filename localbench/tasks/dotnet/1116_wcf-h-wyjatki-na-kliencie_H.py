# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wcf-h-wyjatki-na-kliencie
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_natywny_dotnet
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
"""wcf-h-wyjatki-na-kliencie — WCF: klient widzi ogólny błąd zamiast przyczyny

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wcf-h-wyjatki-na-kliencie", domain="wcf", level=4,
             tags=["edge", "statyczna"],
             title="WCF: klient widzi ogólny błąd zamiast przyczyny",
             prompt=(
                 "Serwis zgłasza wyjątek z czytelnym opisem, ale klient widzi tylko jedno zdanie "
                 "o niepowodzeniu i nie wie, co poszło nie tak. Wyjaśnij, dlaczego reszta "
                 "informacji nie dociera do wołającego, i co zrobić, żeby obsługa niepowodzeń była "
                 "użyteczna."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["wyjątk", "wyjatk", "błąd", "blad", "szczegół", "szczegol", "stos"],
                 ["nie ujawnia", "ukryw", "ukrywan", "maskowan", "włączan", "wlaczan"],
                 ["fault", "błąd umowy", "błąd kontraktu", "blad umowy", "kontrakt", "typ błędu", "typ bledu"],
                 ["własn", "wlasn", "mapowan", "przekaz", "opak", "kod", "komunikat"],
             ]),
             solution=(
                 "Domyślnie usługa nie UJAWNIA szczegółów WYJĄTKU poza serwerem — klient dostaje "
                 "ogólny BŁĄD, żeby nie wyciekły STOSY wywołań i informacje wewnętrzne. Szczegóły "
                 "można włączyć w konfiguracji (tryb wysyłania wyjątków), ale to rozwiązanie dla "
                 "środowiska developerskiego, nie produkcyjnego. Poprawnie: zdefiniować WŁASNY "
                 "typ BŁĘDU w UMOWIE (element błędu z KODEM i KOMUNIKATEM) i MAPOWAĆ wyjątki "
                 "logiki na ten typ, a klient powinien obsługiwać go jawnie. Wtedy PRZEKAZANE są "
                 "dane potrzebne do reakcji, a nie stos wywołań. Dodatkowo: logować pełne "
                 "szczegóły po stronie serwera z identyfikatorem korelacji i zwracać ten "
                 "identyfikator klientowi — diagnostyka bez wyciekania wnętrza."),
             expect="Szczegóły wyjątku są domyślnie ukrywane; własny typ błędu w umowie i mapowanie + korelacja w logach.")
]


def fill() -> None:
    register(_T)
