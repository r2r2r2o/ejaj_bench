"""bash-u-ciasteczka-bezpieczne — Bash: skrypt z hasłem w ciasteczku (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="bash-u-ciasteczka-bezpieczne", domain="bash", difficulty=5, tags=["statyczna"],
             title="Bash: skrypt z hasłem w ciasteczku (ultra hard)",
             prompt=(
                 "Napisz skrypt, który pobiera dane z API z tokenem pobranym ze zmiennej "
                 "środowiskowej i nie wycieka go do logów ani do listy procesów. Wskaż pułapki."
             ),
             max_tokens=1150,
             evaluator=must_have([
                 ["curl", "wget", "http"],
                 ["-h ", "--header", "authorization", "nagłówek", "naglowek"],
                 ["set +x", "xtrace", "nie loguj", "bez logowania", "maskuj", "redakcj"],
                 ["ps", "lista procesów", "lista procesow", "argumenty", "argv", "widać w ps"],
                 ["plik", "chmod", "600", "uprawnie", "netrc", "config"],
                 ["kod wyjścia", "status", "sprawdź odpowiedź", "sprawdz odpowiedz", "http_code"],
             ]),
             solution=(
                 "Token przekazywać przez nagłówek w `curl -H \"Authorization: Bearer $TOKEN\"` "
                 "(albo plik `.netrc`/config z `chmod 600`), nigdy jako argument `-u`/URL — "
                 "argumenty widać na liście procesów przez `ps` i w historii powłoki. W skrypcie "
                 "wyłączyć `xtrace` (`set +x`) albo maskować token, żeby nie trafił do logu. "
                 "Czytać sekret z pliku o uprawnieniach 600 albo ze zmiennej środowiskowej, nie "
                 "z argumentu. Na końcu sprawdzić `http_code`/kod wyjścia, bo cichy 401 daje "
                 "puste dane."
             ),
             expect="Nagłówek zamiast argumentu (ps!), set +x, plik 600, sprawdzenie http_code.")
]


def fill() -> None:
    register(_T)
