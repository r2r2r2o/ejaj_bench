"""linux-df-du — Linux: df a du (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.util import fold_diacritics
import re

def _df_du_eval(text: str, _reference: str = '') -> tuple[float, str]:
    """Wiąże opis filesystemu i ścieżek z odpowiednim poleceniem (heurystycznie)."""
    import re
    from localbench.util import fold_diacritics
    body = fold_diacritics((text or '').lower())
    mentions = list(re.finditer(r'(?<![\w-])(df|du)(?![\w-])', body))
    facts = {'df': False, 'du': False}
    for i, mention in enumerate(mentions):
        end = mentions[i + 1].start() if i + 1 < len(mentions) else len(body)
        segment = body[mention.end():end]
        segment = re.sub(r'[^.!?]*\?', '', segment)
        if mention.group() == 'df':
            scope = re.search(r'system(?:u|ow|y|ie)? plik|partycj|wolumin|filesystem|file system', segment)
            metric = re.search(r'zajet|woln|dostepn|pojemn|wykorzyst|uzyci', segment)
        else:
            scope = re.search(r'katalog|plik|sciez|path|file|folder', segment)
            metric = re.search(r'rozmiar|zajet|zuzyc|wykorzyst|uzyci|disk usage', segment)
        if scope and metric:
            facts[mention.group()] = True
    if all(facts.values()):
        return 1.0, 'df: system plików; du: ścieżki'
    return (0.5 if any(facts.values()) else 0.0), 'brak rozróżnienia df dla systemu plików i du dla ścieżek'

_T: list[Task] = [
    Task(key="linux-df-du", domain="linux", difficulty=1, lang="pl",
         title="Linux: df a du (banalne)",
         prompt="Czym różni się `df -h` od `du -sh *`? Który pokazuje zajętość systemu plików?",
         max_tokens=400,
         evaluator=_df_du_eval,
         expect="`df -h` pokazuje zajętość systemów plików (partycji), a `du -sh` rozmiar katalogów/plików.")
]


def fill() -> None:
    register(_T)
