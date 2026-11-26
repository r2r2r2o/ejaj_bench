"""gh-znajdz-konfiguracje — GitHub: odczyt pliku z repo bez klonowania

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _gh_file_case(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    checks = {
        "gh api contents": "gh api" in body and "contents" in body,
        "pyproject": "pyproject.toml" in body,
        "jq/filtr": "--jq" in body or "jq " in body,
        "branch/ref": "-f ref=" in body or "ref=" in body or "?ref=" in body,
    }
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())

_T: list[Task] = [
    Task(
        key="gh-znajdz-konfiguracje", domain="programowanie", difficulty=2, lang="pl", tags=["github"],
        title="GitHub: odczyt pliku z repo bez klonowania",
        prompt=(
            "Bez klonowania repozytorium `pallets/flask` chcesz odczytać zawartość `pyproject.toml` i sprawdzić "
            "wymagania wersji Pythona.\n"
            "Podaj (1) polecenie `gh api` zwracające ten plik, (2) polecenie `gh api` z filtrem `jq` na konkretne "
            "pole `requires-python`, (3) jedno zdanie, jak to zrobić dla innego brancha.\n"
            "Komendy w ```bash."
        ),
        max_tokens=700,
        evaluator=lambda text, _r=(""): _gh_file_case(text),
        expect="gh api repos/pallets/flask/contents/pyproject.toml | gh api .../pyproject.toml?ref=main --jq ... ; dla innego brancha dodaj ?ref=<branch>",
    )
]


def fill() -> None:
    register(_T)
