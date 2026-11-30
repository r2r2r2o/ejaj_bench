# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=logo-u-pierwiastek
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=web_api_formaty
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
"""logo-u-pierwiastek — Logo: pierwiastek kwadratowy bez funkcji (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key='logo-u-pierwiastek', domain='logo',
             level=6,
             tags=[],
             title='Logo: pierwiastek kwadratowy bez funkcji (U)',
             prompt='Oblicz w Logo pierwiastek kwadratowy liczby dodatniej metodą powtarzanego uśredniania (Herona), bez wywoływania SQRT. Opisz metodę, podaj warunek stopu i wyjaśnij, od czego zależy liczba potrzebnych kroków.',
             max_tokens=1100,
             # F0457: Logo MA pierwiastek (Berkeley SQRT, mini-interpreter sqrt) —
             # zadanie polega na własnej pętli, nie na braku funkcji. Stabilizacja
             # zależy od startu i tolerancji: nie ma uniwersalnej liczby kroków.
             # Zaprzeczenie istnienia SQRT i uniwersalna liczba kroków to błędne tezy.
             evaluator=reject_specific_claim(must_have([
                 ['herona', 'średnią z', 'srednia z'],
                 ['a/x', '(x + a/x)', '(x+a/x)', 'iloraz'],
                 ['zbieżność jest kwadratowa', 'zbieznosc jest kwadratowa', 'kwadratowa'],
                 ['liczba poprawnych cyfr', 'poprawnych cyfr', 'podwaja'],
                 ['warunek stopu', 'warunek stop', 'tolerancj', 'epsilon',
                  'różnica kolejnych', 'roznica kolejnych', 'dokładności', 'dokladnosci'],
                 ['zależy od', 'zalezy od', 'od startu', 'od przybliżenia', 'od przyblizenia',
                  'od tolerancji', 'nie ma uniwersalnej', 'brak uniwersalnej',
                  'startu i tolerancji'],
             ]), [r"nie ma funkcji pierwiastka", r"nie ma pierwiastka",
                   r"brak funkcji pierwiastka", r"logo nie zna pierwiastka",
                   r"zawsze stabilizuje sie po", r"zawsze po \d+ krokach"]),
             solution='Metoda Herona dla a > 0: zacznij od dowolnego dodatniego przybliżenia x (np. a/2), a potem powtarzaj x = (x + a/x)/2 — każdy krok liczy ŚREDNIĄ z bieżącego przybliżenia i ILORAZU a/x. Zbieżność jest kwadratowa: liczba poprawnych cyfr mniej więcej podwaja się w każdym kroku. Warunek stopu: iterujesz, aż różnica kolejnych przybliżeń spadnie poniżej tolerancji (|x(n+1) − x(n)| < epsilon) albo |x² − a| < delta. Liczba kroków zależy od startu i tolerancji — nie ma uniwersalnej liczby: bliski start z luźną tolerancją to 2–3 kroki, daleki start z ostrą to kilkanaście. Pętla repeat z tym wzorem, bez wywoływania SQRT (choć Logo tę funkcję ma, zadanie polega na własnej implementacji).', expect="""Metoda Herona dla a > 0: zacznij od dowolnego dodatniego przybliżenia x (np. a/2), a potem powtarzaj x = (x + a/x)/2 — każdy krok liczy ŚREDNIĄ z bieżącego przybliżenia i ILORAZU a/x. Zbieżność jest kwadratowa: liczba poprawnych cyfr mniej więcej podwaja się w każdym kroku. Warunek stopu: iterujesz, aż różnica kolejnych przybliżeń spadnie poniżej tolerancji (|x(n+1) − x(n)| < epsilon) albo |x² − a| < delta. Liczba kroków zależy od startu i tolerancji — nie ma uniwersalnej liczby: bliski start z luźną tolerancją to 2–3 kroki, daleki start z ostrą to kilkanaście. Pętla repeat z tym wzorem, bez wywoływania SQRT (choć Logo tę funkcję ma, zadanie polega na własnej implementacji).""")
]


def fill() -> None:
    register(_T)
