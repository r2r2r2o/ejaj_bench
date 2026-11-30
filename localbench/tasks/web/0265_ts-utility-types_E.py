# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ts-utility-types
# verifier_kind=exec
# execution_requirement=always
# capability_group=web_api_formaty
# answer_schema={"max_chars":1600,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=kod
# === TASK-SPEC-V3 END ===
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
        key="ts-utility-types", domain="typescript", level=2, lang="pl",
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
        expect="```ts\ninterface User { id: number; name: string; email: string; createdAt: Date }\n\ntype UserPatch = Partial<Omit<User, 'id' | 'createdAt'>>;\n```\nUserPatch: pola poza id i createdAt, opcjonalne.",
    )
]


def fill() -> None:
    register(_T)
