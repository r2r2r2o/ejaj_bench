"""Warstwa wydajnosciowa: prefill, decode, TTFT, powtarzalnosc, zuzycie CPU/RAM."""
from __future__ import annotations

from .client import LLMClient, LLMError, ProcessLoadSampler
from .config import ModelConfig, Settings
from .util import median, percentile

# Neutralny tekst do rozgrzewki/prefillu (~1200 znakow, ~350-450 tokenow).
_FILLER = (
    "Poniższy akapit służy wyłącznie do pomiaru szybkości przetwarzania promptu. "
    "Benchmark mierzy, ile tokenów model przetwarza w fazie prefill oraz ile tokenów generuje "
    "w fazie decode. Warto powtórzyć pomiar kilka razy, aby ograniczyć wpływ szumu systemowego, "
    "thermal throttlingu i pracy innych procesów. Wynik podawany jest jako mediana z serii pomiarów; "
    "obok mediany raportujemy też percentyl 90, który pokazuje najgorszy realistyczny przypadek. "
)

SPEED_PROMPTS = [
    {
        "name": "krotki",
        "prompt": "Opisz w trzech zdaniach, do czego służy menedżer pakietów w systemie Linux.",
        "max_tokens": 128,
    },
    {
        "name": "sredni",
        "prompt": "Wyjaśnij krok po kroku, jak działa algorytm quicksort, i podaj pseudokod.",
        "max_tokens": 256,
    },
    {
        "name": "dlugi-prefill",
        "prompt": (_FILLER * 3) + "\n\nNa podstawie powyższego akapitu napisz jedno zdanie streszczenia.",
        "max_tokens": 96,
    },
]


def run_speed(
    client: LLMClient,
    model: ModelConfig,
    settings: Settings,
    prompt_key: str | None = None,
    runs: int = 5,
) -> dict:
    """Pomiar szybkosci. Kazdy pomiar to jedno zadanie; wynik = mediana serii."""
    prompts = [p for p in SPEED_PROMPTS if prompt_key in (None, p["name"])]
    if not prompts:
        raise ValueError(f"Nieznany prompt wydajnosciowy: {prompt_key}. Dostepne: {[p['name'] for p in SPEED_PROMPTS]}")

    # 1. rozgrzewka - pierwsze zapytanie laduje model i KV cache, wiec nie liczymy go do wyniku
    warmup_t0 = client.chat(
        model.served_model_name,
        [{"role": "user", "content": "Napisz słowo: gotowe."}],
        max_tokens=8,
        temperature=0.0,
        stream=False,
    )

    per_prompt: dict[str, dict] = {}
    for spec in prompts:
        records = []
        for i in range(runs):
            sampler = ProcessLoadSampler()
            sampler.start()
            try:
                resp = client.chat(
                    model.served_model_name,
                    [{"role": "user", "content": spec["prompt"]}],
                    max_tokens=spec["max_tokens"],
                    temperature=settings.temperature,
                    seed=settings.seed + i,
                    # LM Studio /api/v0 podaje `stats` TYLKO bez streamu (bug #676),
                    # a to własnie stats są prawdziwym pomiarem tok/s. Przy zwykłym
                    # /v1 (llama-server) stream zostaje — tam `timings` przychodzą w SSE.
                    stream=not getattr(client, "use_v0", False),
                )
            except LLMError as exc:
                return {"ok": False, "error": str(exc), "prompt": spec["name"]}
            load = sampler.stop()
            records.append(
                {
                    "run": i + 1,
                    "prompt_tokens": resp.prompt_tokens,
                    "predicted_tokens": resp.predicted_tokens,
                    "prefill_tps": resp.prefill_tps,
                    "decode_tps": resp.decode_tps,
                    "ttft_s": resp.ttft_s,
                    "wall_s": resp.wall_s,
                    "cpu_pct_median": load["cpu_pct_median"],
                    "rss_mb_max": load["rss_mb_max"],
                }
            )

        prefill = [r["prefill_tps"] for r in records]
        decode = [r["decode_tps"] for r in records]
        ttft = [r["ttft_s"] for r in records]
        wall = [r["wall_s"] for r in records]
        per_prompt[spec["name"]] = {
            "max_tokens": spec["max_tokens"],
            # mediana po tokenach, nie srednia srednich
            "prefill_tps": median(prefill),
            "prefill_tps_p90": percentile(prefill, 90),
            "decode_tps": median(decode),
            "decode_tps_p90": percentile(decode, 90),
            "decode_min": min([d for d in decode if d is not None], default=None),
            "ttft_s": median(ttft),
            "wall_s": median(wall),
            "prompt_tokens": median([r["prompt_tokens"] for r in records if r["prompt_tokens"]]),
            "predicted_tokens": median([r["predicted_tokens"] for r in records if r["predicted_tokens"]]),
            "cpu_pct_median": median([r["cpu_pct_median"] for r in records if r["cpu_pct_median"]]),
            "rss_mb_max": max([r["rss_mb_max"] for r in records if r["rss_mb_max"]], default=None),
            "runs": records,
        }

    main = per_prompt.get("sredni") or next(iter(per_prompt.values()))
    return {
        "ok": True,
        "warmup_wall_s": round(warmup_t0.wall_s, 3),
        "summary": {
            "prefill_tps": main["prefill_tps"],
            "decode_tps": main["decode_tps"],
            "ttft_s": main["ttft_s"],
            "decode_tps_p90": main["decode_tps_p90"],
        },
        "prompts": per_prompt,
        "throughput_source": warmup_t0.raw_meta.get("throughput_source"),
        "server": client.server_info(),
    }
