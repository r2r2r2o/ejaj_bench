"""test_0607_reference_answers_score_high — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
Wyjątek: dobór ogrodzenia ``` nie jest już „python dla wszystkiego spoza mapy”
(2026-12-11) — patrz komentarz przy `FENCE`, bo ta fabrykowana mutacja dawała
11 fałszywych rozjazdów wzorców.
"""
from __future__ import annotations

from localbench.tasks import TASKS
from localbench.quality import _evaluate
import os
import sys
import pytest
pytestmark = [pytest.mark.slow, pytest.mark.toolchain]

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_reference_answers_score_high():
    """Wzorcowe odpowiedzi musza dawac pelny punkt - inaczej zadanie jest zepsute."""
    from localbench.quality import _evaluate
    from localbench.tasks import TASKS

    # `kind` -> jezyk ogrodzenia. Brak wpisu NIE znaczy „opakuj w python”:
    # doklejenie ogrodzenia Pythona prozie zmienia zadaniu odpowiedz, wiec test
    # zaczynal mierzyc wlasna mutacje. Dotychczasowe `.get(task.kind, "python")`
    # nie rozroznialo „to proza” od „nie wiem”, wiec ogrodzenie dostawalo 1648
    # odpowiedzi (text 1635 + ts 7 + json 3 + tf 3). Census prosto z TASKS, nie
    # z grepa plikow: text 1635, code 68, sql 16, cs 13, c 10, cpp 8, java 8,
    # postgres 8, kotlin 7, ts 7, json 3, tf 3 — razem 1786
    # (log ~/0607fix-20261211T021315Z.log).
    # Zmierzone parami (~/triage0607-20261211T020857Z.log): 11 rozjazdow, wszystkie
    # `kind="text"`, kazde bez ogrodzenia 1,00 (10 razy 0,00 -> 1,00, a
    # `xml-h-namespaces` 0,75 -> 1,00). Prawdziwej rozjezdnosci wzorca nie ma ani
    # jednej — byly tylko te 11 pomiarow wlasnego ogrodzenia testu.
    FENCE = {"code": "python", "sql": "sql", "cs": "csharp", "postgres": "sql",
             "kotlin": "kotlin", "c": "c", "cpp": "cpp", "java": "java",
             "ts": "typescript", "tf": "hcl", "json": "json"}
    # Proza: ogrodzenie jest bledem z zalozenia (grader liczy slowa albo kotwiczy
    # odpowiedz od pierwszego znaku). Swoja sciezka, swiadomie, nie „brak mapy”.
    BEZ_OGRODZENIA = {"text"}

    failures = []
    rozjezd_mapy = set()
    for task in TASKS:
        if task.solution:
            ans = task.solution
            if task.key in {
                "instrukcje-h-liczba-od-tylu", "instr-json", "instr-format-tabela",
                "adv-h-srednia-z-niczego", "algorytmika-h-zachlanne-nie-optymalne",
                "logika-u-zdanie-o-sobie", "llm-json-out", "fil-v-kwant-istnienie",
            }:
                # Grader ocenia podany układ tekstu, nie sztuczną oprawę kodu.
                answer = ans
            elif ans.lstrip().startswith("```"):
                answer = ans          # wzorzec już opakowany (hard_top.py) — nie dublujemy
            elif task.kind in BEZ_OGRODZENIA:
                answer = ans
            elif task.kind in FENCE:
                answer = f"```{FENCE[task.kind]}\n{ans}\n```"
            else:
                # Nowy `kind` w rejestrze to decyzja, nie wypadek. Bez tej linii
                # nowy rodzaj zadania prześlizgnąłby się bez sprawdzenia, że jego
                # wzorzec w ogóle przechodzi własny ewuator.
                rozjezd_mapy.add(task.kind)
                answer = ans
        elif task.expect:
            answer = task.expect
        else:
            continue
        # Brak toolchainu (INFRASTRUKTURA) to brak pomiaru, nie wynik.
        try:
            score, detail = _evaluate(task, answer)
        except Exception as exc:  # noqa: BLE001
            if "INFRASTRUKTURA" in str(exc) or "Toolchain" in type(exc).__name__:
                continue
            raise
        if score < 0.8:
            failures.append((task.key, score, detail[:120]))
    assert not rozjezd_mapy, f"kind bez decyzji o ogrodzeniu: {sorted(rozjezd_mapy)}"
    assert not failures, failures

