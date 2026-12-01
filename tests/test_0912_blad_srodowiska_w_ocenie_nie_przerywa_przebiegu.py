"""test_0912_blad_srodowiska_w_ocenie_nie_przerywa_przebiegu — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.client import LLMClient, LLMError
from localbench.config import ModelConfig, Settings
from typing import cast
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
    def ocen(task, text, **kwargs):
        if text == 'x':
            raise PermissionError(5, "Access is denied", "answer.exe")
        return oryginal(task, text, **kwargs)

    quality._evaluate = ocen
    keys = ['basic-stolica-francji', 'basic-dodawanie', 'wiedza-stolice']
    model = ModelConfig(name='m')
    settings = Settings(reset_context_per_task=False, continue_on_errors=False)
    try:
        for concurrency in (1, 2):
            out = quality.run_quality(cast(LLMClient, Klient()), model, settings, keys=keys,
                                      concurrency=concurrency, progress=False, shuffle=False)
            assert len(out["tasks"]) == len(keys)
            assert out["infra_skips"] == len(keys)
            assert out["model_errors"] == 0, (concurrency, out["model_errors"])
            assert not out.get("partial_abort"), out.get("partial_abort")
            assert out["tasks"][0]["detail"].startswith("POMINIĘTO: INFRASTRUKTURA")
            assert all(row['score'] is None and row['grade_stage'] == 'grading' for row in out['tasks'])
    finally:
        quality._evaluate = oryginal

    # strona NAPRAWY: prawdziwy błąd modelu (nie środowiska) DALEJ jest błędem
    # modelu — inaczej poprawka ukrywałaby porażki modelu jako „wina środowiska”
    class AwariaSerwera(Klient):
        def chat(self, *args, **kwargs):
            raise LLMError("timeout serwera")

    out = quality.run_quality(cast(LLMClient, AwariaSerwera()), model, settings, keys=keys,
                              concurrency=1, progress=False, shuffle=False)
    assert out["model_errors"] == 3, out["model_errors"]
    assert out["infra_skips"] == 0, out["infra_skips"]
    assert out.get("partial_abort"), "3 błędy modelu powinny przerwać przebieg"

