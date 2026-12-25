# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=c-v-printf-znak
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_natywny_dotnet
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
"""c-v-printf-znak — C: printf czyta znak jako liczbę (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='c-v-printf-znak', domain='c',
             level=5,
             tags=[],
             title='C: printf czyta znak jako liczbę (V)',
             prompt='Funkcja wypisuje dla litery ogromną liczbę zamiast znaku. Kod jest poprawny składniowo. Co jest przyczyną i jak to naprawić?',
             max_tokens=950,
             evaluator=must_have([
                 ['%c', '%d', 'specyfikator', 'format'],
                 ['promocj', 'promocja', 'int', 'rzutowan', 'konwersj'],
                 ['char', 'pojedynczego znaku'],
                 ['bit znaku', 'rozszerza się', 'rozszerza sie'],
             ]),
             solution='Przyczyna: niezgodność SPECYFIKATORA formatu z typem argumentu. `%d` oczekuje int, a przekazano char — wtedy następuje PROMOCJA do int i wypisywany jest KOD ZNAKU, np. 97, a nie sam znak. Naprawdę ogromna liczba pojawia się, gdy ujemny `char` wypisze `%u` (przy promocji powiela się bit znaku) albo gdy zamiast znaku przekazano wskaźnik, np. "a". Poprawnie: `%c` dla pojedynczego znaku, `%d` tylko wtedy, gdy naprawdę chcemy kodu. Uwaga na drugą stronę pułapki: `%c` z argumentem int wypisze znak o takim kodzie, a nie liczbę. Dlatego warto włączyć ostrzeżenia (-Wformat) i pilnować, by specyfikator odpowiadał typowi — w C kompilator sprawdza to tylko przy znanych prototypach.',
             expect="""Przyczyna: niezgodność SPECYFIKATORA formatu z typem argumentu.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: promocj, promocja, int, rzutowan, konwersj, char, pojedynczego znaku, bit znaku, rozszerza się, rozszerza sie.""")
]


def fill() -> None:
    register(_T)
