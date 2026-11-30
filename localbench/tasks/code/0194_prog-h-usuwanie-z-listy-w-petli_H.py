# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prog-h-usuwanie-z-listy-w-petli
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""prog-h-usuwanie-z-listy-w-petli — Programowanie: pętla po liście i usuwanie w trakcie (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="prog-h-usuwanie-z-listy-w-petli", domain="programowanie",
             level=4, tags=["edge"],
             title="Programowanie: pętla po liście i usuwanie w trakcie (H)",
             prompt=(
                 "Funkcja ma usunąć z listy wszystkie liczby parzyste:\n\n"
                 "```python\n"
                 "def bez_parzystych(xs):\n"
                 "    for x in xs:\n"
                 "        if x % 2 == 0:\n"
                 "            xs.remove(x)\n"
                 "    return xs\n"
                 "```\n\n"
                 "Dla `[2, 4, 6]` wynik to `[4]`. Dla `[2, 4, 5]` wynik to `[4, 5]`. Wyjaśnij, "
                 "dlaczego element zostaje, i podaj poprawną wersję."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["indeks", "przesuwa", "przesunię", "przesuniecie", "przesunięcie"],
                 ["iterator", "iteracj"],
                 ["pomija", "pomin", "opuszcza", "przeskakuje"],
                 ["lista składana", "list comprehensions", "nową listę", "nowa liste",
                  "nowej listy", "kopia", "kopię", "kopie"],
                 ["x % 2 == 1", "x % 2", "niepodzieln", "x % 2 != 0"],
             ]),
             solution=(
                 "Element zostaje, bo usunięcie zmienia listę PODCZAS iteracji: ITERATOR trzyma "
                 "wewnętrzny INDEKS, a po `remove` wszystkie późniejsze elementy PRZESUWAJĄ się "
                 "o jedną pozycję w lewo. Iteracja przechodzi do następnego INDEKSU i w ten "
                 "sposób POMIJA element, który właśnie wskoczył na zwolnione miejsce. "
                 "Dla [2, 4, 5]: iterator stoi na 2 (indeks 0), usuwa je; 4 trafia na indeks 0, "
                 "iterator idzie na indeks 1 — czyli na 5 — i 4 nigdy nie zostaje sprawdzone. "
                 "Dla [2, 4, 6] także zostaje pominięte 4, więc wynikiem jest [4]. "
                 "Poprawka: nie modyfikuj listy, którą iterujesz — zbuduj NOWĄ LISTĘ, np. "
                 "`return [x for x in xs if x % 2 != 0]`, albo iteruj po kopii "
                 "(`for x in xs[:]`) i usuwaj z oryginału. Wersja z listą składaną jest "
                 "czystsza: nie zmienia argumentu wejściowego, co samo w sobie jest źródłem "
                 "niespodzianek dla wołającego."
             ),
             expect="remove() przesuwa indeksy, więc iterator pomija element; trzeba budować nową "
                    "listę składaną.")
]


def fill() -> None:
    register(_T)
