# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prawd-u-warunkowanie-na-niezajsciu
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""prawd-u-warunkowanie-na-niezajsciu — Prawdopodobieństwo: warunkowanie na tym, że coś NIE zaszło (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key="prawd-u-warunkowanie-na-niezajsciu", domain="prawdopodobienstwo",
             level=6,
             title="Prawdopodobieństwo: warunkowanie na tym, że coś NIE zaszło (U)",
             prompt=(
                 "W pudełku jest 5 kul: 3 białe i 2 czarne. Losujesz dwie bez zwracania. "
                 "Wiadomo, że W DRUGIM losowaniu nie wypadła kula czarna. Jakie jest "
                 "prawdopodobieństwo, że pierwsza była biała? Student odpowiada 3/5, bo "
                 "„pierwsze losowanie nie zależy od drugiego”. Gdzie jest błąd?"
             ),
             max_tokens=1050,
             # F0427: poprawna odpowiedź to 1/2 (druga biała zostawia 2 białe z 4),
             # a nie 3/4 — grupy premiowały dystraktor i zaprzeczenie 1/2.
             # Jawne zaprzeczenie poprawnej konkluzji („nie 1/2") tnie do 0,5.
             evaluator=reject_specific_claim(must_have([
                 ["1/2", "0,5", "0.5", "50%", "połowa", "polowa", "2/4", "dwie czwarte"],
                 ["nie 3/5", "nie trzy piąte", "nie trzy piate", "nie jest 3/5",
                  "niezależności, której", "niezaleznosci, ktorej", "nie ma niezależności",
                  "nie ma niezaleznosci", "nie są niezależne", "nie sa niezalezne"],
                 ["informacj", "wiedza o wyniku", "wiedza o drugim", "warunkowanie odwrotn",
                  "odwrotn"],
                 ["zależy", "wpływa", "zmienia rozkład", "zmienia rozklad", "aktualizuj", "bayes"],
                 ["bez zwracania", "bez zwracania", "kolejność", "kolejnosc", "tablic"],
             ]), [r"nie\s+(jest\s+|wynosi\s+)?1/2"]),
             solution=(
                 "Odpowiedź to 1/2. „W drugim losowaniu NIE wypadła kula CZARNA” znaczy "
                 "„wypadła BIAŁA”. Błąd studenta: „pierwsze losowanie nie zależy od drugiego” "
                 "— owszem, samo losowanie nie, ale WIEDZA O WYNIKU DRUGIEGO zmienia to, co "
                 "wiemy o pierwszym, bo oba wyniki są powiązane (losowanie BEZ ZWRACANIA). "
                 "To WARUNKOWANIE ODWROTNE i właśnie zadanie dla twierdzenia Bayesa. "
                 "Policzmy: zdarzenie B = „druga kula biała”, P(B) = 3/5. Zdarzenie A = "
                 "„pierwsza biała”. P(A i B) = (3/5)(2/4) = 6/20 = 3/10. Wtedy P(A | B) = "
                 "P(A i B) / P(B) = (3/10) / (3/5) = 1/2. Sprawdzenie TABLICĄ: skoro druga "
                 "jest BIAŁA, to w pierwszym losowaniu zostały 2 białe i 2 czarne z 4 kul — "
                 "czyli 2/4 = 1/2, a nie 3/5 ani 3/4. Kluczowe: wynik 3/5 jest poprawny "
                 "tylko przy braku informacji; po dodaniu warunku prawdopodobieństwo trzeba "
                 "ZAKTUALIZOWAĆ, a nie trzymać się niezależności, której przy losowaniu bez "
                 "zwracania nie ma."
             ),
             expect="""Warunkowanie odwrotne: bez informacji 3/5, z informacją o drugiej białej 1/2 — wiedza o wyniku aktualizuje ocenę.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: nie 3/5, nie trzy piąte, nie trzy piate, nie jest 3/5, niezależności, której, niezaleznosci, ktorej, nie ma niezależności, nie ma niezaleznosci, nie są niezależne, nie sa niezalezne, bez zwracania, bez zwracania, kolejność, kolejnosc, tablic.""")
]


def fill() -> None:
    register(_T)
