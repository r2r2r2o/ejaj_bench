"""ts-utility-types — Utility types: Partial i Pick

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

TS_ONLY = "Zwróć tylko kod TypeScript w bloku ```ts, bez wyjaśnień."

def _bez_komentarzy(src: str) -> str:
    """Kod bez komentarzy liniowych i blokowych (regeksy nie punktują komentarzy)."""
    src = re.sub(r"/\*.*?\*/", " ", src, flags=re.S)
    return re.sub(r"(?m)//.*$", " ", src)

def _ts_omit(text: str, _r: str = "") -> tuple[float, str]:
    """F0466: wymagany zestaw pól to DWA pola — Omit id+createdAt albo Pick name+email.

    Stare required_any zaliczało `Omit<User,'id'>` (createdAt zostaje w typie
    publicznym) na 1.0. Tu: struktura 0.5 + pełny zestaw pól 0.5.
    """
    body = _bez_komentarzy(text or "")
    if not body.strip():
        return 0.0, "brak kodu w odpowiedzi"
    struktura = all([
        re.search(r"type\s+UserPatch", body),
        re.search(r"Partial\s*<", body),
        re.search(r"Omit\s*<|Pick\s*<", body),
    ])
    m_omit = re.search(r"Omit\s*<\s*User\s*,([^>]+)>", body)
    m_pick = re.search(r"Pick\s*<\s*User\s*,([^>]+)>", body)
    zestaw = ((m_omit and "'id'" in m_omit.group(1).replace('"', "'")
               and "'createdAt'" in m_omit.group(1).replace('"', "'"))
              or (m_pick and "'name'" in m_pick.group(1).replace('"', "'")
                  and "'email'" in m_pick.group(1).replace('"', "'")))
    score = 0.5 * struktura + 0.5 * bool(zestaw)
    return score, f"struktura={'ok' if struktura else 'NIE'} | zestaw pól={'ok' if zestaw else 'NIE'}"

_T: list[Task] = [
    Task(
        key="ts-utility-types", domain="typescript", difficulty=2, lang="pl",
        title="Utility types: Partial i Pick",
        prompt=(
            "Masz interfejs `User { id: number; name: string; email: string; createdAt: Date }`. "
            "Zdefiniuj typ `UserPatch` = wszystkie pola poza `id` i `createdAt`, opcjonalne. Użyj "
            "utility types (`Pick`/`Omit` i `Partial`).\n" + TS_ONLY
        ),
        max_tokens=400, kind="ts",
        evaluator=_ts_omit,
        solution="""
interface User { id: number; name: string; email: string; createdAt: Date }

type UserPatch = Partial<Omit<User, 'id' | 'createdAt'>>;
""",
        expect="Partial<Omit<User, 'id' | 'createdAt'>>",
    )
]


def fill() -> None:
    register(_T)
