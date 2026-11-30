# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prog-h-porownanie-float
# verifier_kind=rubric_judge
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""prog-h-porownanie-float — Programowanie: 0,1 + 0,2 nie równa się 0,3 (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have
import math

_T: list[Task] = [
    Task(key="prog-h-porownanie-float", domain="programowanie",
             level=4, tags=["edge"],
             title="Programowanie: 0,1 + 0,2 nie równa się 0,3 (H)",
             prompt=(
                 "W Pythonie `0.1 + 0.2 == 0.3` daje `False`. W C `0.1f + 0.2f == 0.3f` też "
                 "daje fałsz, a w niektórych językach prawdę — zależnie od typu. Wyjaśnij, "
                 "skąd bierze się różnica i jak poprawnie porównywać liczby zmiennoprzecinkowe."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["dwójkow", "dwojkow", "binarn", "bit"],
                 ["nieskończon", "nieskonczon", "nie ma skończonego", "okresow", "przybliżeni",
                  "przyblizenie"],
                 ["epsilon", "tolerancj", "margines", "nie dokładnie", "nie dokladnie"],
                 ["isclose", "math.isclose", "abs(", "fabs(", "wartość bezwzględn", "wartosc bezwzgledn"],
                 ["dziesiętn", "dziesietn", "decimal", "grosz", "ustalonym przecinku",
                  "staloprzecinkow"],
             ]),
             solution=(
                 "Wszystko bierze się z reprezentacji DWÓJKOWEJ: liczba 0,1 nie ma skończonego "
                 "rozwinięcia w systemie o podstawie 2, tak samo jak 1/3 nie ma skończonego "
                 "rozwinięcia dziesiętnie. Typ `double` zapisuje więc przybliżenie, a wynik "
                 "dodawania to 0,30000000000000004 — różnica jest w ostatnich BITACH, nie w "
                 "arytmetyce. Porównanie `==` sprawdza równość dokładną, więc musi zawieść. "
                 "Poprawne porównanie: sprawdzać, czy RÓŻNICA mieści się w TOLERANCJI "
                 "(marginesie), np. `math.isclose(a, b, rel_tol=1e-9)` w Pythonie, `abs(a - b) "
                 "< eps` ręcznie, `fabs` w C. Wartość EPSILON musi być dobrana do skali — "
                 "bezwzględne 1e-9 nie ma sensu dla liczb rzędu 1e12, dlatego lepsze są "
                 "tolerancje względne. Gdy liczy się PIENIĄDZE albo potrzebna jest dokładność "
                 "dziesiętna, nie wolno używać `float` w ogóle: bierzemy `Decimal` (Python), "
                 "typ DZIESIĘTNY (decimal) albo kwoty w GROSZACH jako liczby całkowite — "
                 "ARYTMETYKA STAŁOPRZECINKOWA nie wprowadza błędu reprezentacji. Uwaga na "
                 "szczegół z treści: wersje z `float` i `double` różnią się, bo inna jest "
                 "precyzja (32 vs 64 bity) — dla `float` błąd jest większy i czasem wynik "
                 "„trafia” dokładnie w 0,3, co jest przypadkiem, nie poprawnością."
             ),
             expect="0,1 nie ma skończonego zapisu dwójkowego; porównywać przez epsilon / "
                    "isclose, a pieniądze trzymać w Decimal lub groszach.")
]


def fill() -> None:
    register(_T)
