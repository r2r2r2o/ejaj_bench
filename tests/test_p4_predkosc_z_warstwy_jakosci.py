"""P4: PODSUMOWANIE nie zostawia pustych kolumn wydajności przy `--layers quality`.

Wybrany wariant: uzupełnić z pomiarów warstwy jakości, z jawnym „≈”
i przypisem, że to średnia po zadaniach, a nie mediana z powtórzeń `speed`.
Działa też dla plików zapisanych PRZED zmianą (prefill = tokens_in / TTFT).
"""
from __future__ import annotations

import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def _model(q: dict, speed: dict | None = None) -> dict:
    m = {"name": "bielik-1.5b-v3.0-instruct", "quality": q, "swe": {}, "errors": []}
    if speed is not None:
        m["speed"] = speed
    return m


def _komorki(out: str) -> list[str]:
    wiersz = next(l for l in out.splitlines() if re.match(r"^1\s", l))
    return re.split(r" {2,}", wiersz.strip())


def test_nowy_przebieg_ma_wszystkie_trzy_metryki_oznaczone(capsys=None):
    from localbench.report import console_summary

    q = {"pct": 30.51, "max": 100.0,
         "avg_decode_tps": 18.4, "avg_prefill_tps": 122.6, "avg_ttft_s": 0.25,
         "tasks": [{"decode_tps": 18.4, "prefill_tps": 122.6, "ttft_s": 0.25,
                    "tokens_in": 500, "tokens_out": 100}]}
    out = console_summary({"meta": {}, "models": [_model(q)]})
    kom = _komorki(out)

    assert kom[4:7] == ["≈18.4", "≈123", "≈250 ms"], kom
    assert "NIE mediana z powtórzeń warstwy speed" in out
    assert "szacunek" not in out          # prefill był realnie zapisany


def test_stary_plik_odtwarza_prefill_z_tokenow_i_ttft():
    from localbench.report import console_summary

    # plik sprzed P4: brak avg_*, brak prefill_tps w rekordach
    q = {"pct": 30.51, "max": 100.0, "tasks": [
        {"decode_tps": 20.0, "ttft_s": 0.5, "tokens_in": 500, "tokens_out": 100},
        {"decode_tps": 10.0, "ttft_s": 0.5, "tokens_in": 500, "tokens_out": 100},
    ]}
    out = console_summary({"meta": {}, "models": [_model(q)]})
    kom = _komorki(out)

    assert kom[4] == "≈15.0"                    # średni decode z rekordów
    assert kom[5] == "≈1000"                   # 500 tokenów / 0.5 s
    assert kom[6] == "≈500 ms"
    assert "szacunek, nie pomiar silnika" in out


def test_warstwa_speed_ma_pierwszenstwo_i_nie_dostaje_znacznika():
    from localbench.report import console_summary

    q = {"pct": 30.51, "max": 100.0, "avg_decode_tps": 18.4,
         "avg_prefill_tps": 122.6, "avg_ttft_s": 0.25, "tasks": []}
    speed = {"summary": {"decode_tps": 55.5, "prefill_tps": 900.0, "ttft_s": 0.12}}
    out = console_summary({"meta": {}, "models": [_model(q, speed)]})
    kom = _komorki(out)

    assert kom[4:7] == ["55.5", "900", "120 ms"], kom
    assert "≈" not in out
    assert "NIE mediana" not in out


def test_brak_jakichkolwiek_pomiarow_zostaje_myslnikiem():
    from localbench.report import console_summary

    out = console_summary({"meta": {}, "models": [_model({"pct": 10.0, "max": 10.0,
                                                          "tasks": []})]})
    assert _komorki(out)[4:7] == ["-", "-", "-"]
    assert "≈" not in out


def test_summarize_liczy_sredni_prefill():
    from localbench.scoring import summarize

    q = summarize([
        {"key": "a", "level": 1, "score": 1.0, "prefill_tps": 100.0},
        {"key": "b", "level": 1, "score": 1.0, "prefill_tps": 200.0},
    ])
    assert q["avg_prefill_tps"] == 150.0


def test_rekord_jakosci_zapisuje_prefill_z_odpowiedzi_klienta():
    """`_run_one_task()` nie może gubić `resp.prefill_tps`."""
    from localbench import quality
    from localbench.tasks import get_task

    class Klient:
        def chat(self, model, messages, **kw):
            class R:
                text = "x"
                out_tokens = 1
                prompt_tokens = 500
                decode_tps = 20.0
                prefill_tps = 333.0
                ttft_s = 0.5
                wall_s = 0.6
                finish_reason = "stop"
                usage = {}
                reasoning = ""
            return R()

    class Model:
        served_model_name = "m"

    class Ustawienia:
        temperature = 0.2
        seed = 1
        answer_chars = 600
        max_tokens_cap = 32
        max_tokens_quality = 10
        continue_on_errors = False

    rec = quality._run_one_task(Klient(), Model(), Ustawienia(),
                                get_task("py-listy-skladane"),
                                cs_compile=False, max_tokens_cap=32)
    assert rec["prefill_tps"] == 333.0, rec


def test_raport_markdown_tez_oznacza_uzupelnione_kolumny(tmp_path):
    from localbench.report import write_markdown

    q = {"pct": 30.51, "max": 100.0, "avg_decode_tps": 18.4,
         "avg_prefill_tps": 122.6, "avg_ttft_s": 0.25,
         "tasks": [{"decode_tps": 18.4, "prefill_tps": 122.6, "ttft_s": 0.25,
                    "tokens_in": 500, "tokens_out": 100}]}
    sciezka = tmp_path / "raport.md"
    write_markdown({"meta": {}, "models": [_model(q)]}, str(sciezka))
    tekst = sciezka.read_text(encoding="utf-8")
    sekcja1 = tekst.split("## 1.")[1].split("## 2.")[0]

    assert "18.4*" in sekcja1 and "123*" in sekcja1 and "250 ms*" in sekcja1, sekcja1
    assert "uzupełnione z pomiarów warstwy jakości" in sekcja1
