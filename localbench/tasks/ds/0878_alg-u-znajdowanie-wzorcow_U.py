# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=alg-u-znajdowanie-wzorcow
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=algorytmy_struktury_krypto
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
"""alg-u-znajdowanie-wzorcow — Algorytmy: wyszukiwanie wzorca bez cofania

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="alg-u-znajdowanie-wzorcow", domain="algorytmy", level=6,
             tags=["statyczna"],
             title="Algorytmy: wyszukiwanie wzorca bez cofania",
             prompt=(
                 "Szukasz wzorca w tekście i nie chcesz, by w najgorszym przypadku czas rósł "
                 "kwadratowo. Opisz metodę, która tego unika, wyjaśnij rolę tablicy przesunięć "
                 "i podaj złożoność."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["kmp", "knuth", "morris", "pratt"],
                 ["prefiks", "prefiksowo", "pi", "funkcja prefiksu", "najdłuższy właściwy"],
                 ["cofni", "backtrack", "nie przesuwa wskaźnika tekstu", "bez cofania"],
                 ["liniow", "O(n+m)", "O(n + m)"],
                 ["najgorsz", "pesymistyczn"],
             ]),
             solution=(
                 "Algorytm KMP (KNUTH-MORRIS-PRATT) NIE COFA wskaźnika tekstu (BEZ COFANIA): po niezgodności "
                 "przesuwa wzorzec, korzystając z TABLICY PREFIKSÓW (funkcji PI). Tablica mówi, "
                 "jaki NAJ DŁUŻSZY WŁAŚCIWY prefiks wzorca jest jednocześnie jego sufiksem na "
                 "pozycji niezgodności. Dzięki temu każdy znak tekstu czytamy raz — złożoność "
                 "LINIOWA O(N+M) również w NAJGORSZYM przypadku, w odróżnieniu od naiwnego "
                 "dopasowania, które cofa i daje O(N·M)."
             ),
             expect="""KMP z tablicą prefiksów; brak cofania, O(n+m) w najgorszym przypadku.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: cofni, backtrack, nie przesuwa wskaźnika tekstu, bez cofania.""")
]


def fill() -> None:
    register(_T)
