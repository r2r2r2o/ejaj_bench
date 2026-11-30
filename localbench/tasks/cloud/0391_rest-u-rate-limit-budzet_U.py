# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rest-u-rate-limit-budzet
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=web_api_formaty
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
"""rest-u-rate-limit-budzet — Limit szybkości: budżet, nagłówki i 429

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="rest-u-rate-limit-budzet", domain="rest", level=6,
             title="Limit szybkości: budżet, nagłówki i 429",
             prompt=(
                 "API dopuszcza 1000 żądań na minutę na klucz, ale klienci raportują nagłe serie "
                 "odrzuceń mimo niskiego średniego ruchu. Wyjaśnij mechanizm i zaprojektuj "
                 "zachowanie klienta."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["oken", "token bucket", "dziur", "leaky"],
                 ["burst", "seria", "pik", "nagły"],
                 ["429", "too many requests", "odrzuc"],
                 ["retry-after", "retry after"],
                 ["backoff", "wykładnicz", "jitter", "losow"],
                 ["rozproszon", "wiele instancji", "współdzielon", "kilku węzł"],
             ]),
             solution=(
                 "Rozbieżność bierze się z OKRESOWOŚCI: limit liczy się w oknie, a klient potrafi "
                 "wysłać całą SERIĘ (burst, pik) na początku okna i wyczerpać BUDŻET — token bucket "
                 "pozwala na chwilowy nadmiar, ale potem odrzuca. Poprawna obsługa po stronie "
                 "klienta: respektować `Retry-After`, przy 429 czekać i ponawiać z WYKŁADNICZYM "
                 "BACKOFFEM plus losowy JITTER, żeby nie zsynchronizować ponowień. Kluczowe przy "
                 "wielu instancjach: budżet musi być WSPÓŁDZIELONY (jeden licznik rozproszony), "
                 "inaczej każda instancja osobno wyczerpuje limit i sumarycznie przekraczacie pulę."
             ),
             expect="""Burst wyczerpuje okno; Retry-After, backoff+jitter, wspólny licznik.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: oken, token bucket, dziur, leaky, 429, too many requests, odrzuc, rozproszon, wiele instancji, współdzielon, kilku węzł.""")
]


def fill() -> None:
    register(_T)
