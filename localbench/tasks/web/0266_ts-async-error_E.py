"""ts-async-error — async/await i obsługa błędów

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

def _ts_fetch(text: str, _r: str = "") -> tuple[float, str]:
    """F0467: błąd musi nieść kod statusu — status i json() to NIE zamienniki.

    Stare required_any traktowało `res.status` i `.json()` jako alternatywy,
    więc `throw new Error('fetch failed')` + json() dawało 1.0.
    Tu: baza ze struktury, ale throw bez statusu w pobliżu tnie do 0.5.
    """
    body = _bez_komentarzy(text or "")
    if not body.strip():
        return 0.0, "brak kodu w odpowiedzi"
    skladowe = [
        bool(re.search(r"async\s+function|async\s*\(", body)),
        bool(re.search(r"Promise\s*<\s*T\s*>", body)),
        bool(re.search(r"await\s+fetch", body)),
        bool(re.search(r"\.ok\b", body)),
        bool(re.search(r"\bthrow\b", body)),
        bool(re.search(r"\.json\s*\(\s*\)", body)),
    ]
    base = sum(skladowe) / len(skladowe)
    m = re.search(r"\bthrow\b", body)
    # Status w oknie ±150 znaków od throw (template, konkatenacja, pole obiektu).
    status_ok = bool(m and re.search(r"status", body[max(0, m.start() - 150):m.start() + 150], re.I))
    score = base if (not m or status_ok) else min(base, 0.5)
    # Bez .json() funkcja nie zwraca sparsowanego JSON (istota zadania).
    if not skladowe[5]:
        score = min(score, 0.5)
    return round(score, 2), (f"baza={base:.2f} | status przy throw="
                             f"{'ok' if status_ok else 'NIE (cięcie do 0.5)' if m else 'brak throw'}")

_T: list[Task] = [
    Task(
        key="ts-async-error", domain="typescript", difficulty=2, lang="pl",
        title="async/await i obsługa błędów",
        prompt=(
            "Napisz funkcję `fetchJson<T>(url: string): Promise<T>`, która pobiera URL przez `fetch`, "
            "rzuca błąd z kodem statusu, gdy `!res.ok`, i zwraca sparsowany JSON. Użyj generyka i `await`.\n"
            + TS_ONLY
        ),
        max_tokens=600, kind="ts",
        evaluator=_ts_fetch,
        solution="""
export async function fetchJson<T>(url: string): Promise<T> {
  const res = await fetch(url);
  if (!res.ok) {
    throw new Error(`HTTP ${res.status} dla ${url}`);
  }
  return (await res.json()) as T;
}
""",
        expect="fetch + !res.ok + throw + res.json()",
    )
]


def fill() -> None:
    register(_T)
