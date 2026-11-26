"""test_1543_f0354_pwsh_erroraction_guard — wyodrębnione z tests/test_shard08_prompt_guards_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

ACC = {
    "edge-timezone": (
        "Luka od 02:00 do 02:59:59 w dniu 29.03.2026 — godzina 2:30 nie "
        "istnieje (gap), zegar przeskakuje na 3:00. Praktyka: przechowuj czas "
        "w UTC jako aware datetime (zoneinfo), konwertuj na lokalny tylko "
        "do wyświetlania."
    ),
    "pwsh-erroraction": (
        "$ErrorActionPreference = 'Stop'\n"
        "try { ryzykowna_operacja }\n"
        "catch { [Console]::Error.WriteLine($_.Exception.Message); exit 1 }\n"
        "finally { sprzatanie }"
    ),
    "bash-v-set-e": (
        "set -e nie działa w warunku if/while ani po &&/||; pipefail zmienia "
        "status potoku na najbardziej na prawo niezerowy. Podpowłoka "
        "(subshell) dziedziczy opcje, a potok | while przechwytuje i maskuje "
        "status (zamaskowany przez ostatni etap)."
    ),
    "wiedza-nauka": "1) K\n2) wat\n3) bilion",
    "wiedza-informatyka": (
        "1) Idempotentność: wielokrotne wykonanie daje ten sam skutek.\n"
        "2) O(n log n) to asymptotyczne ograniczenie wzrostu liczby operacji.\n"
        "3) Indeks pozwala wyszukać w strukturze drzewiastej bez pełnego "
        "skanowania."
    ),
}


def test_f0354_pwsh_erroraction_guard():
    t = get_task("pwsh-erroraction")
    assert _evaluate(t, t.solution or "")[0] == 1.0
    assert _evaluate(t, t.prompt or "")[0] <= 0.5
    assert _evaluate(t, ACC["pwsh-erroraction"])[0] == 1.0

