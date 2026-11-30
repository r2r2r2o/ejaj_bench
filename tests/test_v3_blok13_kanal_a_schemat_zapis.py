"""Aktualna semantyka postwalidacji i obcięcia rekordu kanału A."""
import json
from types import SimpleNamespace

from localbench.tasks import get_task
from localbench.v3.self_grade import _channel_a_valid, run_channel_a
from localbench.v3.spec import TaskSpec, channel_a_schema


def test_schema_i_dodatkowe_reguly_lokalnej_walidacji():
    spec = TaskSpec.from_task(get_task("wiedza-stolice"))
    schema = channel_a_schema(spec)
    assert schema["properties"]["pewnosc"] == {"type": "number"}
    assert schema["properties"]["wynik"] == {"type": "string"}
    assert not _channel_a_valid('{"wynik":" ","pewnosc":0.5}', "wynik", "string")
    assert not _channel_a_valid('{"wynik":"x","pewnosc":1.01}', "wynik", "string")
    assert _channel_a_valid('{"wynik":"x","pewnosc":1}', "wynik", "string")


def test_poprawna_pelna_odpowiedz_a_moze_miec_obciety_zapis():
    spec = TaskSpec.from_task(get_task("wiedza-stolice"))
    response = json.dumps({"wynik": "x" * 801, "pewnosc": 0.5})

    class Client:
        def reset_context(self):
            return {}

        def chat(self, model, messages, **kwargs):
            assert kwargs["json_schema"] == channel_a_schema(spec)
            return SimpleNamespace(text=response)

    result = run_channel_a(Client(), SimpleNamespace(name="stub"),
                           SimpleNamespace(seed=1), spec, "B", concurrency=1)
    assert result["channel_a_valid"] is True
    assert result["channel_a_answer_original_chars"] == len(response)
    assert result["channel_a_answer_truncated"] is True
    try:
        json.loads(result["channel_a_answer"])
    except json.JSONDecodeError:
        pass
    else:
        raise AssertionError("oczekiwano utraty części obiektu wskutek obcięcia")
