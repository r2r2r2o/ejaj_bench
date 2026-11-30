# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=crypto-rsa-pulapka-phi
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=algorytmy_struktury_krypto
# answer_schema={"max_chars":1600,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""crypto-rsa-pulapka-phi — Pułapka: φ(n) to nie n−1

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _labeled_nums(pairs: list[tuple[str, float]]):
    """F0460/F0461: każda nazwana wielkość zweryfikowana przy swojej etykiecie.

    nums_all sprawdzał tylko obecność liczb — permutacja etykiet (n↔phi,
    A↔B) dawała 1.0. Tu: parsowanie przypisań `etykieta = liczba`.
    """

    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        body = (text or "").lower()
        if len(body.strip()) < 2:
            return 0.0, "pusta odpowiedź"
        found: dict[str, float] = {}
        for lab, val in re.findall(r"([a-zφ]+)\s*=\s*(-?\d+(?:\.\d+)?)", body):
            found.setdefault(lab, float(val))
        hits = [abs(found.get(lab, float("nan")) - exp) < 1e-6 for lab, exp in pairs]
        notes = [f"{lab}={exp:g}={'ok' if h else 'NIE'}" for (lab, exp), h in zip(pairs, hits)]
        # Bez round(): dokładne ułamki jak F0439 (test pinuje approx(2/3)).
        return sum(hits) / len(pairs), " | ".join(notes)

    # Dobicie 2026-11-24: gołe litery ([d],[a]) to nie frazy wymagane, tylko
    # etykiety parsowania `etykieta = liczba` — requires to pełne przypisania.
    _ev.requires = [[f"{lab} = {exp:g}"] for lab, exp in pairs]  # type: ignore[attr-defined]
    return _ev

_T: list[Task] = [
    Task(key="crypto-rsa-pulapka-phi", domain="kryptografia", level=2, lang="pl", tags=["edge"],
         title="Pułapka: φ(n) to nie n−1",
         prompt=("Mały RSA: p = 11, q = 13. Podaj φ(n) oraz najmniejsze dodatnie d dla e = 7 "
                 "spełniające e·d ≡ 1 (mod φ(n)) — kongruencja względem φ, nie λ. "
                 "Format: `phi = X, d = Y`."),
         max_tokens=400,
         # F0461: doprecyzowana kongruencja (φ, nie λ: przy λ byłoby d = 43)
         # i zakres (najmniejsze dodatnie); wartości przy etykietach (F0460).
         evaluator=_labeled_nums([("phi", 120), ("d", 103)]),
         expect="phi = 120, d = 103 (7·103 = 721 = 6·120 + 1). Uwaga: φ(n) = 120, a nie 142 (n−1).")
]


def fill() -> None:
    register(_T)
