"""androidsdk-v-uprawnienie-odmowa — Android SDK: uprawnienie zadeklarowane, a dostęp odmówiony (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='androidsdk-v-uprawnienie-odmowa', domain='androidsdk',
             difficulty=4,
             tags=['statyczna'],
             title='Android SDK: uprawnienie zadeklarowane, a dostęp odmówiony (V)',
             prompt='Manifest zawiera deklarację uprawnienia, a wywołanie kończy się błędem bezpieczeństwa. Na nowszym systemie działa jeszcze inaczej. Co trzeba sprawdzić?',
             max_tokens=950,
             evaluator=must_have([
                 ['requestpermissions', 'poprosić', 'poprosic', 'prośb', 'prosb'],
                 ['tylko zapowiedź', 'tylko zapowiedz', 'niebezpiecznych'],
                 ['poziom api', 'poziomie api', 'wersji systemu'],
                 ['cofnąć zgodę', 'cofnac zgode', 'stan zgody'],
             ]),
             solution='Deklaracja w manifeście to tylko zapowiedź — dla uprawnień NIEBEZPIECZNYCH trzeba jeszcze POPROSIĆ o zgodę w czasie działania i sprawdzić jej STAN. Bez tego wywołanie kończy się błędem bezpieczeństwa. Druga oś: POZIOM API zmienia zasady — niektóre uprawnienia od pewnej WERSJI systemu działają inaczej (np. dostęp do plików, powiadomienia, lokalizacja w tle), więc kod musi obsługiwać różne warianty. Trzecia: użytkownik może ODMÓWIĆ albo cofnąć zgodę, więc ścieżka odmowy musi być obsłużona, a nie tylko ścieżka sukcesu. Diagnostyka: sprawdzić, czy prośba jest wysyłana, jaki jest wynik i czy kod działa na docelowym poziomie API.',
             expect='Deklaracja w manifeście to tylko zapowiedź — dla uprawnień NIEBEZPIECZNYCH trzeba jeszcze POPROSIĆ o zgodę w czasie działania i sprawdzić jej STAN.')
]


def fill() -> None:
    register(_T)
