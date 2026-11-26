"""test_1098_0094_yaml_paraphrases — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0094_yaml_paraphrases():
    cases = [
        ('yaml-h-wielolinijkowy-tekst', 'Zapis | zachowuje znaki końca wiersza, więc wybierz go na skrypt powłoki. Zapis > zastępuje pojedyncze przejścia do następnego wiersza odstępem, z wyjątkami dla pustych i bardziej wciętych wierszy; służy do prozy w jednym akapicie.'),
        ('yaml-v-wartosc-null', 'Wszystkie trzy zapisy dają None. Brak pola oznacza, że nie należy ono do zbioru kluczy słownika. Pusty napis zapisz jako "". Obecność badaj wyrażeniem `"klucz" in mapa`, zamiast badać prawdziwość odczytanej wartości.'),
        ('yaml-h-wciecie-tabulatorem', 'Specyfikacja YAML zabrania tabów w roli wcięcia: wymagane są spacje. Edytor wyświetla tab jak kilka odstępów, ale parser odrzuca go błędem. Włącz pokazywanie białych znaków i zamianę tabów na spacje; wyrównuj rodzeństwo. Tab wewnątrz poprawnie wciętego literału jest danymi.'),
    ]
    for key, answer in cases:
        task = get_task(key)
        assert _evaluate(task, answer)[0] == 1
        assert _evaluate(task, task.solution)[0] == 1
        assert _evaluate(task, task.prompt)[0] < .5

