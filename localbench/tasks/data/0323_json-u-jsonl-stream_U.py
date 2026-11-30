# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=json-u-jsonl-stream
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
"""json-u-jsonl-stream — JSON Lines: walidacja i częściowe parsowanie

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have
import json

_T: list[Task] = [
    Task(key="json-u-jsonl-stream", domain="json", level=6,
             title="JSON Lines: walidacja i częściowe parsowanie",
             prompt=(
                 "Plik ma 10 mln linii w formacie JSON Lines. Linia 5 000 000 jest ucięta w połowie "
                 "obiektu, a linia 7 000 001 zawiera tabulator w środku napisu. Zaproponuj "
                 "przetwarzanie strumieniowe, które nie wczyta pliku do pamięci i wskaże problemy."
             ),
             max_tokens=1250,
             evaluator=must_have([
                 ["iteracji linii", "linia po linii", "streaming", "strumieniow"],
                 ["try/except", "json.loads", "jsondecodeerror", "parsowan"],
                 ["pomij", "zapis do pliku błęd", "log"],
                 ["numer linii", "index", "licznik"],
                 ["json lines", "jsonl", "jeden obiekt na lini"],
                 ["newline", "\\n", "splitlines", "znak końca linii"],
             ]),
             solution=(
                 "Przetwarzanie idzie w ITERACJI LINII po jednej (streaming, np. `for line in fh`), "
                 "a każdą linię parsujemy pojedynczo w `try/except json.JSONDecodeError`. Błąd nie "
                 "przerywa pracy: linię POMIJAMY i zapisujemy do pliku błędów razem z jej NUMEREM "
                 "(licznik). Format JSON Lines wymaga, by jeden obiekt zajmował dokładnie jedną "
                 "linię, więc tabulator w środku napisu jest legalny tylko jako escape `\\t` — surowy "
                 "tabulator trzeba wykryć. Ucięcie w połowie obiektu złapie parser; różnicę "
                 "zrobi też rozbijanie po `newline` (splitlines), nie po spacji."
             ),
             expect='Iteracja linii, try/except na JSONDecodeError, pomijanie + numer linii.\n\nDodatkowo, pojęcia kluczowe w tej odpowiedzi: iteracji linii, linia po linii, streaming, strumieniow, json lines, jsonl, jeden obiekt na lini, newline, \\n, splitlines, znak końca linii.')
]


def fill() -> None:
    register(_T)
