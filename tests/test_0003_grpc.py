"""Regresje oceny odpowiedzi o gRPC."""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_grpc(old_review_answers):
    keys = ('grpc-h-limit-rozmiaru-komunikatu', 'grpc-u-backpressure-strumien', 'grpc-v-deadline-propagacja')
    for key in keys:
        t = get_task(key)
        assert t is not None and t.solution is not None, key
        assert _evaluate(t, t.solution)[0] == 1, (key, _evaluate(t, t.solution))
        assert _evaluate(t, t.prompt)[0] < .5, key
        assert _evaluate(t, old_review_answers[key])[0] < 2/3, (key, _evaluate(t, old_review_answers[key]))
    t = get_task(keys[1])
    assert t is not None
    valid = 'gRPC domyślnie stosuje transportową kontrolę przepływu HTTP/2: kiedy odbiorca przestaje pobierać wiadomości, nadawca zostaje wstrzymany po wyczerpaniu okien. Serwer powinien respektować zakończenie write/await i trzymać tylko ograniczoną liczbę wiadomości w locie, zamiast produkować je do nieograniczonej kolejki. Klient powinien przetwarzać rekordy strumieniowo bez nieograniczonego buforowania. Własne potwierdzenia aplikacyjne nie są obowiązkowe; są opcją, gdy potrzebne jest potwierdzenie rzeczywistego przetworzenia.'
    assert _evaluate(t, valid)[0] == 1

