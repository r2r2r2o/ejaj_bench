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
        key="prog-api-design", domain="programowanie", difficulty=3, lang="pl",
        title="Projekt API REST",
        prompt=(
            "Zaprojektuj 3 endpointy REST do zarządzania zadaniami (tasks): lista z filtrowaniem po statusie, "
            "utworzenie, zmiana statusu. Podaj metodę, ścieżkę i kody odpowiedzi."
        ),
        max_tokens=600,
        evaluator=lambda text, _r=(""): _eval_rest(text),
        expect="GET /tasks?status=, POST /tasks, PATCH /tasks/{id}",
    )
]


def fill() -> None:
    register(_T)
