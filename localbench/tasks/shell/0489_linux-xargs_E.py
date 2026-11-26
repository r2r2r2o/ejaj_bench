"""linux-xargs — Linux: xargs bezpiecznie

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="linux-xargs", domain="linux", difficulty=2, lang="pl", title="Linux: xargs bezpiecznie",
         prompt=("Dlaczego `find . -name '*.txt' | xargs rm` i `ls *.log | wc -l` są ryzykowne? "
                 "Podaj bezpieczne zamienniki (dwa polecenia)."),
         max_tokens=550,
         evaluator=kw([("xargs spacje/NUL", ["spacj", "null", "-0", "-null", "cudzysłow", "szczególn", "specjaln"]),
                       ("rm -rf ryzyko", ["pust", "-r", "przypadkow", "ryzyk", "bezpieczn"]),
                       ("find -exec", ["find", "-exec", "-delete", "-print0"]),
                       ("glob/wc", ["wc -c", "grep -c", "awk end", "-maxdepth"])]),
         expect="`ls | wc -l` psuje się przy pustym globie i nazwach ze znakami nowej linii — użyj `find ... -print0 | xargs -0` "
                "albo `find ... -exec rm -- {} +`; liczenie: `find . -maxdepth 1 -name '*.log' -type f -printf x | wc -c`.")
]


def fill() -> None:
    register(_T)
