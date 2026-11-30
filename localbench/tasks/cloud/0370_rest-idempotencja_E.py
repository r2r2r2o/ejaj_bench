# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rest-idempotencja
# verifier_kind=consistency
# execution_requirement=none
# capability_group=web_api_formaty
# answer_schema={"max_chars":1400,"typ":"string","wynik_pole":"wynik"}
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
"""rest-idempotencja — REST: idempotencja metod

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _idempotent(text: str) -> tuple[float, str]:
    # F0489: bezwarunkowe „PATCH: tak" to błąd (metoda nie jest idempotentna
    # z definicji) — wymagana kwalifikacja (zależy/warunkowo/nie zawsze).
    body = (text or "").lower()
    m_patch = re.search(r"patch\s*:\s*tak\b", body)
    patch_tak = m_patch is not None
    kw = ("zależ", "zalez", "warunk", "nie zawsze", "może być",
          "moze byc", "merge patch", "json merge", "json patch",
          "przyrostow", "z definicji")
    patch_kw = any(k in body for k in kw)
    # Kwalifikator musi stać PRZY „PATCH: tak" (okno ±80) — odległe „zależy"
    # ze śmiecia nie legalizuje bezwarunkowego tak (dryf testu śmieciowego).
    kw_blisko = (m_patch is not None and any(
        k in body[max(0, m_patch.start() - 80):m_patch.end() + 80] for k in kw))
    patch_ok = (patch_kw and not patch_tak) or (patch_tak and kw_blisko)
    checks = {
        "GET tak": re.search(r"get:\s*tak", body) is not None,
        "POST nie": re.search(r"post:\s*nie", body) is not None,
        "PUT tak": re.search(r"put:\s*tak", body) is not None,
        "DELETE tak": re.search(r"delete:\s*tak", body) is not None,
        "PATCH warunkowo": patch_ok,
    }
    score = sum(checks.values()) / len(checks)
    if patch_tak and not kw_blisko:
        score = min(score, 0.5)  # bezwarunkowe „PATCH: tak" to sedno błędu
    return round(score, 2), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())

_T: list[Task] = [
    Task(
        key="rest-idempotencja", domain="rest", level=2, lang="pl",
        title="REST: idempotencja metod",
        prompt=(
            "Które metody HTTP są idempotentne, a która nie? Wymień: GET, POST, PUT, PATCH, DELETE. "
            "Dla PATCH wyjaśnij jednym zdaniem, dlaczego idempotencja bywa problematyczna. "
            "Format: `GET: tak/nie, ..., PATCH: tak/nie/zależy, ...`."
        ),
        max_tokens=350,
        evaluator=lambda text, _r=(""): _idempotent(text),
        # F0489: RFC 5789 nie gwarantuje idempotencji PATCH — zależy od dokumentu
        # (merge bywa idempotentny, operacje przyrostowe nie). Bezwarunkowe „tak" to błąd.
        expect="""GET: tak, POST: nie, PUT: tak, PATCH: zależy (sama metoda, RFC 5789, NIE jest idempotentna z definicji — powtórzenie tego samego merge daje ten sam stan, ale dokument z operacjami przyrostowymi już nie), DELETE: tak. PATCH bywa problematyczny, bo jego idempotencja zależy od przyjętej semantyki.""", solution=("GET: tak, POST: nie, PUT: tak, PATCH: zależy (sama metoda, RFC 5789, NIE jest idempotentna "
                  "z definicji — powtórzenie tego samego merge daje ten sam stan, ale dokument z operacjami "
                  "przyrostowymi już nie), DELETE: tak. PATCH bywa problematyczny, bo jego idempotencja zależy "
                  "od przyjętej semantyki."),
    )
]


def fill() -> None:
    register(_T)
