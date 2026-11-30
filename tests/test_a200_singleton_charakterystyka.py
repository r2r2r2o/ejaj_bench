"""Charakterystyka słownikowego evaluatora, NIE aprobata semantyczna score."""
from localbench.tasks import get_tasks


def test_singleton_slowa_bez_kontekstu_moga_dac_pelny_wynik():
    task = next(t for t in get_tasks() if t.key == 'wzorce-pulapka-singleton')
    negative = ('Globalny stan nie ma wpływu na izolację testów, synchronizacja nigdy '
                'nie jest potrzebna, a wstrzykiwanie zależności nie ma sensu.')
    # Intencjonalnie błędny tekst spełnia warunki słownikowe; wynik jest cechą
    # obecnej implementacji, nie oceną poprawności tej odpowiedzi.
    assert task.evaluator(negative, '')[0] == 1.0


def test_poprawna_parafraza_moze_nie_miec_wymaganych_slow():
    task = next(t for t in get_tasks() if t.key == 'wzorce-pulapka-singleton')
    paraphrase = ('Wspólny obiekt pozwala przenosić zmiany między próbami. '
                  'Dwie próby utworzenia mogą wykonać się jednocześnie i dać dwa obiekty. '
                  'Przekaż zależność przez konstruktor, a jej czas życia dobierz '
                  'w miejscu składania programu.')
    assert task.evaluator(paraphrase, '')[0] == 0.0
    assert task.evaluator(task.solution, '')[0] == 1.0
