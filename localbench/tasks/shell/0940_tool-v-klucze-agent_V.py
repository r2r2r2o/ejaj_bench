"""tool-v-klucze-agent — Narzędzia: klucz działa raz, potem przestaje

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="tool-v-klucze-agent", domain="narzedzia", difficulty=4,
             title="Narzędzia: klucz działa raz, potem przestaje",
             prompt=(
                 "Połączenie bez hasła działa przez chwilę, a potem wraca do pytania o hasło. "
                 "Opisz przyczyny i sposób diagnozy."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["agent", "keys", "ssh-add"],
                 ["przekazywan", "forward", "agent-forwarding"],
                 ["sesj", "wylogowan", "środowisk", "zmienna"],
                 ["uprawnieni", "chmod", "właściciel"],
                 ["-vvv", "verbose", "log"],
                 ["plik", "config", "identityfile", "which"],
             ]),
             solution=(
                 "Najczęściej to AGENT: klucz został dodany do agenta, który żyje tylko w obrębie "
                 "jednej SESJI — po wylogowaniu lub w nowym oknie agent jest inny i klucza nie ma. "
                 "Drugi wariant to PRZEKAZYWANIE agenta: działa tylko przy połączeniach z włączoną "
                 "opcją, a przy łańcuchu skoków po drodze gubi się. Trzeci: środowisko wskazuje "
                 "inny plik klucza, niż myślisz (zmienna wskaże plik, który nie istnieje). Czwarty: "
                 "UPRAWNIENIA pliku zmienione przez kopiowanie. Diagnoza: tryb `-vvv`, sprawdzenie "
                 "listy kluczy w agencie oraz tego, który plik jest faktycznie brany pod uwagę."
             ),
             expect="Agent per sesja, forward, zmienne środowiska, uprawnienia; -vvv.")
]


def fill() -> None:
    register(_T)
