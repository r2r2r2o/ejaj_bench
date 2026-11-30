# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=py-u-rekurencja-i-limit-glebokosci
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
"""py-u-rekurencja-i-limit-glebokosci — Python: rekurencja z pamięcią i limit głębokości (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have
import sys

_T: list[Task] = [
    Task(key="py-u-rekurencja-i-limit-glebokosci", domain="python",
             level=6,
             title="Python: rekurencja z pamięcią i limit głębokości (U)",
             prompt=(
                 "Funkcja rekurencyjna z memoizacją liczy ciąg do n = 5000. Działa dla n = 900, "
                 "a dla 5000 kończy się `RecursionError`, choć liczba unikalnych podproblemów "
                 "jest mała (kilka tysięcy) i memoizacja działa. Wyjaśnij, dlaczego pamięć "
                 "wyników nie pomaga, i podaj dwie poprawki."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["głębokoś", "glebokos", "głębok", "glebok", "stosu", "stos"],
                 ["1000", "tysiąc", "tysiac", "set_sys", "setrecursionlimit"],
                 ["memoizacj", "memo", "pamięć wyników", "pamiec wynikow", "cache", "wynik"],
                 ["nie skraca", "nie zmniejsza", "nie zmienia", "nadal", "ta sama liczba wywołań",
                  "liczba wywołań", "liczbe wywolan"],
                 ["iteracyjn", "pętl", "petl", "while", "for ", "jawnego stosu", "jawnego stosu"],
             ]),
             solution=(
                 "MEMOIZACJA skraca CZAS — nie powtarza obliczeń — ale NIE skraca ŁAŃCUCHA "
                 "WYWOŁAŃ. Funkcja nadal wywołuje się rekurencyjnie w dół do przypadku "
                 "bazowego, więc GŁĘBOKOŚĆ stosu rośnie liniowo z n, niezależnie od tego, ile "
                 "wyników jest w CACHE. Python ma domyślny LIMIT około 1000 ramek "
                 "(RecursionError), stąd działa do 900 i pada przy 5000. Poprawki: (1) "
                 "przepisać na ITERACJĘ (pętla, `while`, `for`) — dla ciągów jednowymiarowych "
                 "to zwykle trywialne i eliminuje problem całkowicie; (2) jeśli rekurencja jest "
                 "naturalna (drzewa, graf), użyć WŁASNEGO JAWNEGO STOSU — lista zadań do "
                 "przetworzenia — która żyje na stercie, a nie na stosie wywołań; (3) "
                 "`sys.setrecursionlimit(...)` podnosi limit, ale to obejście: przy zbyt dużym "
                 "limicie proces może się wysypać na przepełnieniu stosu systemowego, bo ramki "
                 "Pythona i C nakładają się. Wersja (3) bywa potrzebna w algorytmach "
                 "rekurencyjnych w głąb, ale bezpieczniej połączyć ją z (2). Reguła: "
                 "memoizacja to optymalizacja CZASU, a głębokość stosu to osobny wymiar — "
                 "trzeba je leczyć osobno."
             ),
             expect="""Memoizacja nie zmniejsza głębokości stosu; limit ~1000. Iteracja lub jawny stos, setrecursionlimit tylko jako obejście.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: iteracyjn, pętl, petl, while, for, jawnego stosu, jawnego stosu.""")
]


def fill() -> None:
    register(_T)
