"""webforms-v-walidacja-klient-serwer — WebForms: walidacja w przeglądarce przepuszcza złe dane

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="webforms-v-walidacja-klient-serwer", domain="webforms", difficulty=4,
             tags=["statyczna"],
             title="WebForms: walidacja w przeglądarce przepuszcza złe dane",
             prompt=(
                 "Formularz ma walidację po stronie przeglądarki, a i tak do bazy trafiają "
                 "niepoprawne wartości. Wyjaśnij, gdzie trzeba powtórzyć sprawdzanie i dlaczego "
                 "samo sprawdzenie w przeglądarce nie wystarcza."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["pominięt", "pominiety", "obejśc", "obejsc", "wyłączon", "wylaczon", "ręczn", "reczn", "nie ufa"],
                 ["serwer", "stronie serwera", "po stronie serwera", "po stronie usług"],
                 ["powtórz", "powtorz", "te same reguł", "te same regul", "wspóln", "wspoln", "jedno źródł"],
                 ["bezpieczenstw", "wstrzykn", "wstrzykniec", "uprawnie", "spójnośc", "spojnosc"],
             ]),
             solution=(
                 "Sprawdzenie w PRZEGLĄDARCE jest wyłącznie wygodą dla użytkownika: można je "
                 "WYŁĄCZYĆ, OBEJŚĆ albo wysłać żądanie RĘCZNIE, więc nigdy nie jest "
                 "zabezpieczeniem. Dlatego te same reguły trzeba POWTÓRZYĆ PO STRONIE SERWERA — "
                 "najlepiej w JEDNYM WSPÓLNYM ŹRÓDLE (wspólne reguły używane po obu stronach), "
                 "żeby nie rozjechały się z czasem. Walidacja serwerowa chroni przed niepoprawnymi "
                 "danymi, WSTRZYKNIĘCIEM treści, obejściem UPRAWNIEŃ i utratą SPÓJNOŚCI, a także "
                 "służy jako miejsce komunikatów błędów. Wniosek: przeglądarka filtruje, serwer "
                 "decyduje — jeśli reguła istnieje tylko po jednej stronie, to jest tylko po "
                 "niewłaściwej."
             ),
             expect="Walidacja przeglądarkowa jest do obejścia; te same reguły po stronie serwera w jednym źródle.")
]


def fill() -> None:
    register(_T)
