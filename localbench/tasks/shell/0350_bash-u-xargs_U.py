"""bash-u-xargs — Bash: xargs, spacje i puste (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="bash-u-xargs", domain="bash", difficulty=5, tags=["statyczna"],
             title="Bash: xargs, spacje i puste (ultra hard)",
             prompt=(
                 "Polecenie: `ls | xargs rm`. Katalog ma pliki: `a.txt`, `b c.txt` "
                 "oraz `-rf`.\n"
                 "a) Co dokładnie się stanie i dlaczego?\n"
                 "b) Dlaczego `b c.txt` sprawia problem?\n"
                 "c) Jak napisać to bezpiecznie — dwie poprawki?\n"
                 "d) Dlaczego `ls` jako źródło jest złym pomysłem?"
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["rozdziel", "dzieli", "spacj", "biał"], 
                 ["-rf", "opcj", "flaga", "rm -rf"],
                 ["null", "-0", "print0", "znak końca"],
                 ["find", "find .", "-exec"],
                 ["nowa linia", "newline", "biał", "nazw"],
                 ["usun", "skasuje", "niebezpieczn", "groźn"],
             ]),
             solution=(
                 'a) `xargs` rozdziela wejście po BIAŁYCH ZNAKACH, więc `b c.txt` staje '
                 'się dwoma argumentami (`b` i `c.txt`), a `-rf` zostanie potraktowane '
                 'jako OPCJA `rm`. Wynik: `rm -rf` na argumentach z wejścia — potencjalnie '
                 'usuwa katalogi, nie tylko pliki.\n'
                 'b) Spacja w nazwie rozjeżdża się na dwa słowa, bo xargs nie wie, że '
                 'to jedna nazwa.\n'
                 'c) Poprawki: (1) `find . -maxdepth 1 -name "*.txt" -print0 | '
                 'xargs -0 rm --`, (2) użyć `-exec rm -- {} +`. Zawsze `--` przed listą, '
                 'żeby nazwa zaczynająca się od `-` nie stała się opcją.\n'
                 'd) `ls` wypisuje nazwy po nowej linii, ale nie ma sposobu na '
                 'jednoznaczne rozdzielenie nazw ze spacjami — parsowanie `ls` jest '
                 'z natury niebezpieczne.'
             ),
             expect="xargs dzieli po białych znakach, -rf jako opcja; użyj find -print0/xargs -0.")
]


def fill() -> None:
    register(_T)
