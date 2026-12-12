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


def _source_summary(records: list[dict]) -> str | None:
    """Jedno źródło prób, brak deklaracji albo jawnie mieszane źródła."""
    sources = {record.get("throughput_source") for record in records}
    return next(iter(sources)) if len(sources) == 1 else "mieszane" if sources else None


_METRIC_NAMES = ("prefill_tps", "decode_tps")
_METRIC_SOURCES = frozenset({"serwer_timings", "szacunek_usage_zegar", "szacunek_fragmenty_zegar",
                             "lmstudio_usage_ttft", "lmstudio_stats"})


def _metric_sources(resp) -> dict[str, str | None]:
    """Wyłącznie zadeklarowane źródła wartości, bez wnioskowania z ogólnej etykiety."""
    raw = resp.raw_meta.get("throughput_metric_sources")
    raw = raw if isinstance(raw, dict) else {}
    return {name: raw[name] if (getattr(resp, name) is not None
                                and isinstance(raw.get(name), str)
                                and raw[name] in _METRIC_SOURCES) else None
            for name in _METRIC_NAMES}


def _metric_source_summary(records: list[dict]) -> dict[str, str | None]:
    """Opis serii, w tym nieznane/brakujące próby, nie wskazanie elementu mediany."""
    result = {}
    for name in _METRIC_NAMES:
        sources = {r["throughput_metric_sources"][name] for r in records}
        result[name] = next(iter(sources)) if len(sources) == 1 else "mieszane" if sources else None
    return result


def run_speed(
    client: LLMClient,
    model: ModelConfig,
    settings: Settings,
    prompt_key: str | None = None,
    runs: int = 5,
) -> dict:
    """Pomiar szybkosci. Kazdy pomiar to jedno zadanie; wynik = mediana serii."""
    if type(runs) is not int or runs < 1:
        raise ValueError("runs musi być dodatnią liczbą całkowitą")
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
                    seed=settings.seed + i if settings.seed is not None else None,
                    # LM Studio /api/v0 podaje `stats` TYLKO bez streamu (bug #676),
                    # a to własnie stats są prawdziwym pomiarem tok/s. Przy zwykłym
                    # /v1 (llama-server) stream zostaje — tam `timings` przychodzą w SSE.
                    stream=not getattr(client, "use_v0", False),
                )
            except LLMError as exc:
                return {"ok": False, "error": str(exc), "prompt": spec["name"]}
            finally:
                # Także przy błędzie, nieoczekiwanym wyjątku i Ctrl+C.
                load = sampler.stop()
            source = resp.raw_meta.get("throughput_source")
            if not isinstance(source, str) or not source.strip():
                source = None
            records.append(
                {
                    "run": i + 1,
                    "throughput_source": source,
                    "throughput_metric_sources": _metric_sources(resp),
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
            "max_tokens": resp.raw_meta.get("request_max_tokens", spec["max_tokens"]),
            "throughput_source": _source_summary(records),
            "throughput_metric_sources": _metric_source_summary(records),
            # mediana po tokenach, nie srednia srednich
            "prefill_tps": median(prefill),
            "prefill_tps_p90": percentile(prefill, 90),
            "decode_tps": median(decode),
            "decode_tps_p90": percentile(decode, 90),
            "decode_min": min([d for d in decode if d is not None], default=None),
            "ttft_s": median(ttft),
            "wall_s": median(wall),
            "prompt_tokens": median([r["prompt_tokens"] for r in records if r["prompt_tokens"] is not None]),
            "predicted_tokens": median([r["predicted_tokens"] for r in records if r["predicted_tokens"] is not None]),
            "cpu_pct_median": median([r["cpu_pct_median"] for r in records if r["cpu_pct_median"] is not None]),
            "rss_mb_max": max([r["rss_mb_max"] for r in records if r["rss_mb_max"] is not None], default=None),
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
        "throughput_source": _source_summary([
            record for prompt in per_prompt.values() for record in prompt["runs"]
        ]),
        "throughput_source_scope": "measured_requests",
        "server": client.server_info(),
    }
