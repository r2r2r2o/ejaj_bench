# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prog-api-design
# verifier_kind=consistency
# execution_requirement=none
# capability_group=kod_python_dane
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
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
"""prog-api-design — Projekt API REST

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _eval_rest(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    get_list = "get" in body and "tasks" in body
    post_create = "post" in body and "tasks" in body
    patch_update = any(k in body for k in ("patch", "put")) and any(k in body for k in ("{id}", ":id", "/tasks/"))
    codes = any(k in body for k in ("200", "201", "204"))
    score = (0.3 * get_list + 0.25 * post_create + 0.25 * patch_update + 0.2 * codes)
    return score, f"GET lista={get_list}, POST={post_create}, aktualizacja={patch_update}, kody={codes}"

_T: list[Task] = [
    Task(
        key="prog-api-design", domain="programowanie", level=3, lang="pl",
        title="Projekt API REST",
        prompt=(
            "Zaprojektuj 3 endpointy REST do zarządzania zadaniami (tasks): lista z filtrowaniem po statusie, "
            "utworzenie, zmiana statusu. Podaj metodę, ścieżkę i kody odpowiedzi."
        ),
        max_tokens=600,
        evaluator=lambda text, _r=(""): _eval_rest(text),
        expect="GET /tasks?status= — lista z filtrem po statusie (200). POST /tasks — utworzenie (201). PATCH /tasks/{id} — zmiana statusu (200; dla nieznanego id: 404).",
    )
]


def fill() -> None:
    register(_T)
