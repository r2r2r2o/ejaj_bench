"""Shard08 followup: guardy promptowe F0324/F0354/F0360/F0363/F0365.

Audyt 2026-11-24 wykazał 5 promptów ≥ 2/3 (w tym pwsh-erroraction 1.0).
Każdy fix: ref 1.0, prompt ≤ 0.5, akcept review 1.0.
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


def test_f0324_edge_timezone_guard():
    t = get_task("edge-timezone")
    assert _evaluate(t, t.solution or "")[0] == 1.0
    assert _evaluate(t, t.prompt or "")[0] <= 0.5
    assert _evaluate(t, ACC["edge-timezone"])[0] == 1.0


def test_f0324_english_gap_accepted():
    t = get_task("edge-timezone")
    en = (
        "The gap from 02:00 through 02:59:59 does not exist; store "
        "timezone-aware UTC and convert to local only for display."
    )
    assert _evaluate(t, en)[0] >= 2 / 3


def test_f0324_datetime_literal_not_hour_anchor():
    # Sam literał datetime z promptu nie może łapać grupy godzinowej.
    t = get_task("edge-timezone")
    assert _evaluate(t, "datetime(2026, 3, 29, 2, 30) w strefie Europe/Warsaw")[0] <= 0.5


def test_f0354_pwsh_erroraction_guard():
    t = get_task("pwsh-erroraction")
    assert _evaluate(t, t.solution or "")[0] == 1.0
    assert _evaluate(t, t.prompt or "")[0] <= 0.5
    assert _evaluate(t, ACC["pwsh-erroraction"])[0] == 1.0


def test_f0354_prose_without_script_capped():
    t = get_task("pwsh-erroraction")
    prose = (
        "Ustaw $ErrorActionPreference = 'Stop', użyj try/catch/finally, "
        "w catch zapisz $_.Exception.Message i zrób exit 1."
    )
    assert _evaluate(t, prose)[0] <= 0.5


def test_f0360_set_e_guard():
    t = get_task("bash-v-set-e")
    assert _evaluate(t, t.solution or "")[0] == 1.0
    assert _evaluate(t, t.prompt or "")[0] <= 0.5
    assert _evaluate(t, ACC["bash-v-set-e"])[0] == 1.0


def test_f0360_naprawia_not_prawo():
    t = get_task("bash-v-set-e")
    assert _evaluate(t, "Trzeba naprawić skrypt z pipefail i potokiem while if.")[0] <= 0.5


def test_f0363_science_guard():
    t = get_task("wiedza-nauka")
    assert _evaluate(t, t.solution or "")[0] == 1.0
    assert _evaluate(t, t.prompt or "")[0] == 0.0
    assert _evaluate(t, ACC["wiedza-nauka"])[0] == 1.0


def test_f0363_wrong_symbol_and_unit_rejected():
    # FP z review: dwie złe linie przy dobrej trzeciej nie dają całości.
    t = get_task("wiedza-nauka")
    assert _evaluate(t, "1) P\n2) dżul\n3) bilion")[0] < 2 / 3


def test_f0365_informatyka_guard():
    t = get_task("wiedza-informatyka")
    assert _evaluate(t, t.solution or "")[0] == 1.0
    assert _evaluate(t, t.prompt or "")[0] <= 0.5
    assert _evaluate(t, ACC["wiedza-informatyka"])[0] == 1.0


def test_f0365_single_line_capped():
    t = get_task("wiedza-informatyka")
    one = (
        "1) idempotentność, wielokrotny ten sam skutek; 2) O(n log n) wzrost "
        "operacji; 3) indeks szuka w strukturze."
    )
    assert _evaluate(t, one)[0] <= 0.5
