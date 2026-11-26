"""test_0912_blad_srodowiska_w_ocenie_nie_przerywa_przebiegu — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.config import Settings
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_blad_srodowiska_w_ocenie_nie_przerywa_przebiegu():
    """Wada #65: `PermissionError` z ewaluatora zabijał CAŁĄ warstwę jakości.

    Realny przebieg na Windows (1786 zadań, `mistral-7b-instruct-v0.3`):

        !! błąd: PermissionError: [WinError 5] Access is denied:
           'C:\\\\Users\\\\Archi\\\\AppData\\\\Local\\\\Temp\\\\lb-native-zi_nlzi1\\\\answer.exe'

    Antywirus/indeksator trzymał świeżo skompilowany `answer.exe`, więc
    uruchomienie programu dostawało odmowę dostępu — po **jednym** takim
    zadaniu (numer 23) cała warstwa jakości kończyła się błędem, a model
    w podsumowaniu miał jedno zadanie i status „BŁĄD”.

    Przyczyna: w trybie SERIALNYM (domyślnym) `_run_one_task` nie było w
    `try/except`, a tryb równoległy był — więc ten sam błąd dawał rekord tylko
    przy `--jobs 2`.

    Poprawka NIE MOŻE policzyć tego jako błędu modelu: środowisko nie pozwoliło
    ocenić odpowiedzi, więc zadanie wypada z mianownika (`infra_skips`),
    a nie obniża wyniku.
    """
    import os
    import sys

    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from localbench import quality

    class Settings:
        temperature = 0.2
        seed = 1
        answer_chars = 600
        max_tokens_cap = 2400
        continue_on_errors = False

    class Model:
        served_model_name = "m"

    class Klient:
        def chat(self, *a, **kw):
            class R:
                text = "x"
                out_tokens = 1
                prompt_tokens = 1
                decode_tps = 1.0
                ttft_s = 0.1
                wall_s = 0.1
                finish_reason = "stop"
                usage = {}
                reasoning = ""
            return R()

    oryginal = quality._evaluate
    quality._evaluate = lambda *a, **kw: (_ for _ in ()).throw(
        PermissionError(5, "Access is denied", "answer.exe"))
    try:
        for concurrency in (1, 2):
            out = quality.run_quality(Klient(), Model(), Settings(), domains=["python"],
                                      concurrency=concurrency, progress=False, shuffle=False)
            assert len(out["tasks"]) == 20, (concurrency, len(out["tasks"]))
            assert out["infra_skips"] == 20, (concurrency, out["infra_skips"])
            assert out["model_errors"] == 0, (concurrency, out["model_errors"])
            assert not out.get("partial_abort"), out.get("partial_abort")
            assert out["tasks"][0]["detail"].startswith("POMINIĘTO: INFRASTRUKTURA")
    finally:
        quality._evaluate = oryginal

    # strona NAPRAWY: prawdziwy błąd modelu (nie środowiska) DALEJ jest błędem
    # modelu — inaczej poprawka ukrywałaby porażki modelu jako „wina środowiska”
    oryginal2 = quality._evaluate
    quality._evaluate = lambda *a, **kw: (_ for _ in ()).throw(RuntimeError("cokolwiek"))
    try:
        out = quality.run_quality(Klient(), Model(), Settings(), domains=["python"],
                                  concurrency=1, progress=False, shuffle=False)
        assert out["model_errors"] == 3, out["model_errors"]
        assert out["infra_skips"] == 0, out["infra_skips"]
        assert out.get("partial_abort"), "3 błędy modelu powinny przerwać przebieg"
    finally:
        quality._evaluate = oryginal2

