"""Klient HTTP do llama-server (endpoint OpenAI-compatible + natywny /completion + /props)."""
from __future__ import annotations

import json
import threading
import time
from dataclasses import dataclass, field
from typing import Any

import requests

from .config import completion_limits


class LLMError(RuntimeError):
    pass


def context_reset_confirmed(info: Any) -> bool:
    """Pełna deklaracja erase wszystkich znanych slotów wg pól odpowiedzi.

    Funkcja sprawdza typy i liczniki, nie stan pamięci serwera. /completion
    cache_prompt=false nie dowodzi usunięcia starego KV, a częściowy sukces
    nie potwierdza erase slotów, których nie udało się wyczyścić.
    """
    if not isinstance(info, dict) or info.get("slots_erase_confirmed") is not True:
        return False
    total, erased = info.get("slots_total"), info.get("slots_erased")
    return (type(total) is int and type(erased) is int and total > 0 and erased == total)


@dataclass
class LLMResponse:
    text: str
    reasoning: str = ""
    finish_reason: str | None = None
    # serwerowe (dokladne) pomiary z llama.cpp `timings`
    prompt_tokens: int | None = None
    predicted_tokens: int | None = None
    prefill_tps: float | None = None
    decode_tps: float | None = None
    prefill_s: float | None = None
    decode_s: float | None = None
    # klienckie
    wall_s: float = 0.0
    ttft_s: float | None = None
    usage: dict[str, Any] = field(default_factory=dict)
    raw_meta: dict[str, Any] = field(default_factory=dict)

    @property
    def out_tokens(self) -> int | None:
        if self.predicted_tokens is not None:
            return self.predicted_tokens
        return (self.usage or {}).get("completion_tokens")


class LLMClient:
    def __init__(self, base_url: str, api_key: str = "no-key", timeout: int = 900,
                 *, reasoning_effort: str | None = None):
        # Wynik jednorazowej detekcji serwera. Bez tego każde zadanie wysyłało
        # GET /props i POST /completion do LM Studio, które tych endpointów NIE MA —
        # w logu LM Studio pojawiały się dwa [ERROR] na zadanie (200 z {"error": ...}).
        # Wspólny lock chroni leniwą detekcję, nie żądania generowania.
        self._lock = threading.RLock()
        self._server_kind: str | None = None      # "llama.cpp" | "openai" | None
        # Czy serwer ma natywne REST API LM Studio (/api/v0)? Ustawiane RAZ na model
        # przez runner; daje prawdziwe `stats` (tok/s, TTFT) zamiast szacunku.
        # None = jeszcze nie sprawdzano (leniwa detekcja przy pierwszym `chat`).
        self.use_v0: bool | None = None
        self.base_url = base_url.rstrip("/")
        self.api_key = api_key or "no-key"
        self.timeout = timeout
        self.reasoning_effort = reasoning_effort
        # Osobna sesja HTTP na wątek chroni jej mutowalny stan (cookies i nagłówki).
        # Każdy worker może wysłać własne żądanie bez blokady detekcji.
        self._local = threading.local()
        self._session_seed = requests.Session()
        self._session_seed.headers.update(
            {"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"}
        )

    def _tryb_v0(self) -> bool:
        """Czy używać natywnego API LM Studio (`/api/v0`)? Detekcja RAZ na klienta.

        Cała detekcja pod jednym lockiem i z podwójnym sprawdzeniem. Wcześniej
        sprawdzenie `use_v0` i `_server_kind` żyły osobno, więc przy `--jobs 2`
        dwa wątki robiły RÓWNOCZEŚNIE dwie różne sondy: `/props` (server_kind)
        i `/api/v0/models` (use_v0). Pomiar na 2 zadaniach: **3 × GET /props**
        i dwa różne endpointy czatu (`/completion` oraz `/api/v0/chat/...`)
        w jednym przebiegu — czyli różne zadania szły różnymi ścieżkami.
        """
        if self.use_v0 is None:
            with self._lock:
                if self.use_v0 is None:
                    self.use_v0 = self.lmstudio_v0()
        return bool(self.use_v0)

    def _rodzaj_serwera(self) -> str:
        """`llama.cpp` albo `openai` — detekcja RAZ na klienta (patrz `_tryb_v0`)."""
        if self._server_kind is None:
            with self._lock:
                if self._server_kind is None:
                    self._server_kind = "llama.cpp" if self.props() else "openai"
        return self._server_kind

    @property
    def _session(self) -> requests.Session:
        """Sesja HTTP bieżącego wątku (patrz komentarz w `__init__`)."""
        sesja = getattr(self._local, "session", None)
        if sesja is None:
            sesja = requests.Session()
            sesja.headers.update(self._session_seed.headers)
            self._local.session = sesja
        return sesja

    @_session.setter
    def _session(self, sesja: requests.Session) -> None:
        """Podstawia sesję bieżącemu wątkowi.

        Potrzebne testom (wstrzykują własną sesję bez prawdziwego serwera) i przy
        ręcznym ustawianiu nagłówków. Ustawia TYLKO sesję wołającego wątku — inne
        wątki dostaną własne przy pierwszym użyciu, więc nie ma wyścigu.
        """
        self._local.session = sesja

    # ------------------------------------------------------------- infrastruktura
    def health(self, wait_s: float = 3.0) -> str | None:
        """Status serwera. llama-server ma /health; LM Studio (i inne serwery OpenAI-compatible)
        go nie mają — wtedy sprawdzamy /v1/models, żeby nie uznać żywego serwera za martwy."""
        try:
            r = self._session.get(f"{self.base_url}/health", timeout=wait_s)
            if r.ok:
                status = (r.json() or {}).get("status")
                if status:
                    return status
        except Exception:
            pass
        try:
            r = self._session.get(f"{self.base_url}/v1/models", timeout=wait_s)
            if r.ok:
                return "ok (openai-compatible)"
        except Exception:
            pass
        return None

    def lmstudio_v0(self) -> bool:
        """Czy serwer ma natywne REST API LM Studio (`/api/v0`, LM Studio >= 0.3.6)?

        Po co: `/v1/chat/completions` (OpenAI-compatible) zwraca `"stats": {}` —
        PUSTY obiekt. Natywne `/api/v0/chat/completions` zwraca prawdziwe
        `stats.tokens_per_second`, `stats.time_to_first_token` i `stats.generation_time`,
        czyli **pomiar silnika**, a nie szacunek z zegara po stronie klienta.
        """
        try:
            r = self._session.get(f"{self.base_url}/api/v0/models", timeout=5)
            return r.ok and isinstance(r.json(), dict) and "data" in r.json()
        except Exception:
            return False

    @property
    def has_native_timings(self) -> bool:
        """Czy to llama-server (natywne `timings`)? LM Studio ich nie zwraca."""
        return bool(self.props())

    def props(self) -> dict[str, Any]:
        try:
            r = self._session.get(f"{self.base_url}/props", timeout=10)
            if r.ok:
                data = r.json()
                # LM Studio zwraca 200 z {"error": "... Returning 200 anyway"} — to nie są props.
                # Bez tego warunku uznawalibyśmy serwer za llama-server.
                if isinstance(data, dict) and not data.get("error"):
                    return data
        except Exception:
            pass
        return {}

    def server_info(self) -> dict[str, Any]:
        """Co serwer wie o sobie: nazwa modelu, kontekst, liczba slotow, llama.cpp build."""
        props = self.props()
        info: dict[str, Any] = {}
        if props:
            info["model_path"] = props.get("model_path") or props.get("model_alias")
            generation = props.get("default_generation_settings")
            if not isinstance(generation, dict):
                generation = {}
            info["n_ctx"] = generation.get("n_ctx") or props.get("n_ctx")
            info["total_slots"] = props.get("total_slots")
            info["build"] = props.get("build_info") or props.get("system_fingerprint")
            info["chat_template"] = bool(props.get("chat_template"))
        try:
            r = self._session.get(f"{self.base_url}/v1/models", timeout=10)
            if r.ok:
                info["served_models"] = [m.get("id") for m in r.json().get("data", [])]
        except Exception:
            pass
        # LM Studio: /api/v0/models podaje kontekst i stan wczytania (llama-server tego nie ma)
        try:
            r = self._session.get(f"{self.base_url}/api/v0/models", timeout=10)
            if r.ok:
                for m in r.json().get("data", []):
                    info.setdefault("lmstudio_models", []).append(
                        {"id": m.get("id"), "state": m.get("state"),
                         "n_ctx": m.get("max_context_length")}
                    )
        except Exception:
            pass
        return info

    # ------------------------------------------------------------------ generacja
    def chat(
        self,
        model: str,
        messages: list[dict[str, str]],
        *,
        max_tokens: int = 1024,
        temperature: float = 0.0,
        seed: int | None = None,
        stop: list[str] | None = None,
        stream: bool = True,
        json_schema: dict | None = None,
        use_completion_endpoint: bool = False,
        use_v0: bool | None = None,      # None = decyduj po `self.use_v0`
        cache_prompt: bool = False,
        clear_before: bool = False,
        default_reasoning_budget_tokens: int = 0,
    ) -> LLMResponse:
        """Jedno zapytanie; jawny poziom rozumowania ma pierwszeństwo przed domyślną rezerwą."""
        if model is None:
            raise LLMError("Brak nazwy modelu.")
        if self.reasoning_effort is not None:
            if use_completion_endpoint:
                raise LLMError("reasoning_effort wymaga endpointu czatu /v1/chat/completions")
            use_v0 = False  # LM Studio dokumentuje reasoning_effort dla /v1, nie /api/v0.
        if clear_before:
            self.reset_context()
        limits = completion_limits(
            max_tokens, self.reasoning_effort,
            default_reasoning_budget_tokens=default_reasoning_budget_tokens,
        )
        if use_completion_endpoint:
            return self._completion_raw(model, messages, limits["max_tokens"], temperature, seed, stop)
        if use_v0 is None:
            use_v0 = self._tryb_v0()
        if use_v0:
            return self._v0_chat(model, messages, limits["max_tokens"], temperature, seed, stop, json_schema)

        # Domyślną rezerwę doliczamy wszędzie, ale rozszerzenie llama.cpp/Strata
        # wysyłamy automatycznie tylko do serwerów wykrytych przez /props.
        if (self.reasoning_effort is None and default_reasoning_budget_tokens
                and self._rodzaj_serwera() != "llama.cpp"):
            limits.pop("reasoning_budget_tokens", None)

        payload: dict[str, Any] = {
            "model": model,
            "messages": messages,
            **limits,
            "temperature": temperature,
            "stream": stream,
            # Żądanie bez cache; jego obsługa i rzeczywista izolacja zależą od serwera.
            "cache_prompt": bool(cache_prompt),
            "n_keep": 0,
        }
        if self.reasoning_effort is not None:
            payload["reasoning_effort"] = self.reasoning_effort
        if stream:
            # LM Studio domyślnie nie przysyła `usage` w streamie — bez tego nie ma z czego
            # policzyć tok/s. llama.cpp nieznane pola ignoruje, więc to bezpieczne.
            payload["stream_options"] = {"include_usage": True}
        if seed is not None:
            payload["seed"] = seed
        if stop:
            payload["stop"] = stop
        if json_schema:
            payload["response_format"] = {
                "type": "json_schema",
                "json_schema": {"name": "answer", "schema": json_schema, "strict": False},
            }

        started = time.perf_counter()
        content_parts: list[str] = []
        reasoning_parts: list[str] = []
        timings: dict[str, Any] = {}
        usage: dict[str, Any] = {}
        finish: str | None = None
        ttft: float | None = None
        koniec_done = False        # czy serwer przysłał `[DONE]` (patrz wada #46)
        done_flag = False          # `[DONE]` znalezione w treści odpowiedzi nie-streamowej
        # Tylko diagnostyka obserwowanych obiektów SSE; bez treści i bez
        # zmiany obsługi odpowiedzi lub klasyfikacji błędów.
        stream_error_event: bool | None = False if stream else None

        try:
            resp = self._session.post(
                f"{self.base_url}/v1/chat/completions", json=payload, stream=stream, timeout=self.timeout
            )
        except requests.RequestException as exc:
            raise LLMError(f"Blad polaczenia z {self.base_url}: {exc}") from exc
        if resp.status_code >= 400:
            raise LLMError(self._error_hint(resp, model))

        if not stream:
            # LM Studio (i inne serwery OpenAI-compatible) na nieznany endpoint odpowiada
            # 200 z {"error": ...}. Bez tego sprawdzenia dostawaliśmy mylące
            # "Expecting value: line 1 column 1" zamiast prawdziwej przyczyny.
            try:
                data = resp.json()
            except ValueError as exc:
                # Niektóre serwery/proxy ignorują `stream: false` i streamują mimo to.
                # Zamiast wywalać błąd, potraktujmy SSE tak, jakby przyszło w streamie.
                if resp.text.lstrip().startswith("data:"):
                    parts, reason_parts, ok = [], [], False
                    for line in resp.text.splitlines():
                        line = line.strip()
                        if not line.startswith("data:"):
                            continue
                        chunk = line[5:].strip()
                        if chunk == "[DONE]":
                            ok = True
                            done_flag = True
                            break
                        try:
                            obj = json.loads(chunk)
                        except ValueError:
                            continue
                        for ch in obj.get("choices") or []:
                            delta = ch.get("delta") or {}
                            if delta.get("content"):
                                parts.append(delta["content"])
                            if delta.get("reasoning_content"):
                                reason_parts.append(delta["reasoning_content"])
                            if ch.get("finish_reason"):
                                finish = ch["finish_reason"]
                        if obj.get("usage"):
                            usage = obj["usage"]
                    if parts:
                        # Wada #48: `parts` szły do `content_parts`, a POTEM jeszcze
                        # raz przez `data["choices"]` niżej — w odpowiedzi nie-streamowej
                        # tekst był ZDUBLOWANY („Odpowiedz jest dobra.Odpowiedz jest dobra.”).
                        # Skoro przechwyciliśmy SSE, dalej traktujemy to jak strumień:
                        # treść jest już w `content_parts`, `data` tylko uzupełnia metadane.
                        content_parts.extend(parts)
                        reasoning_parts.extend(reason_parts)
                        data = {"choices": [{"message": {}, "finish_reason": finish}],
                                "usage": usage}
                    else:
                        raise LLMError(
                            f"Serwer streamował mimo `stream: false`, a odpowiedź nie zawiera treści: "
                            f"{resp.text[:200]!r}") from exc
                else:
                    raise LLMError(
                        f"Serwer zwrócił odpowiedź, która nie jest JSON ({resp.status_code}): "
                        f"{resp.text[:200]!r}") from exc
            if isinstance(data, dict) and data.get("error"):
                raise LLMError(f"Serwer zwrócił błąd w treści (HTTP 200): {str(data['error'])[:300]}")
            koniec_done = done_flag
            choice = (data.get("choices") or [{}])[0]
            msg = choice.get("message") or {}
            content_parts.append(msg.get("content") or "")
            reasoning_parts.append(msg.get("reasoning_content") or "")
            finish = choice.get("finish_reason")
            timings = data.get("timings") or {}
            usage = data.get("usage") or {}
            # Ta sama kontrola co w strumieniu (wada #46 → tu #48): odpowiedź
            # nie-streamowa z treścią, ale BEZ `finish_reason`/`[DONE]`/`usage`/
            # `timings` to urwana odpowiedź serwera, nie „odpowiedź modelu”.
            if (content_parts and any(content_parts) and finish is None
                    and not koniec_done and not usage and not timings):
                raise LLMError(
                    f"przerwana odpowiedź z {self.base_url}: brak finish_reason, [DONE], "
                    f"usage i timings (otrzymano {sum(len(p) for p in content_parts)} znaków)")
        else:
            # UWAGA: nie uzywamy decode_unicode=True — requests wtedy dekoduje jako latin-1
            # i psuje polskie znaki. Linie SSE dzielimy na bajtach (UTF-8 nie ma 0x0A w srodku znaku).
            try:
                chunks_iter = resp.iter_lines(decode_unicode=False)
                for raw_line in chunks_iter:
                    if not raw_line:
                        continue
                    line = raw_line.decode("utf-8", errors="replace") if isinstance(raw_line, bytes) else raw_line
                    sse_data = line.startswith("data:")
                    if sse_data:
                        line = line[5:].strip()
                    if not line:
                        continue
                    if line == "[DONE]":
                        # `[DONE]` to pełnoprawny sygnał zakończenia (serwery
                        # OpenAI-compatible często NIE wysyłają `finish_reason`).
                        koniec_done = True
                        continue
                    try:
                        chunk = json.loads(line)
                    except json.JSONDecodeError:
                        continue
                    if sse_data and isinstance(chunk, dict) and chunk.get("error") is not None:
                        stream_error_event = True
                    if chunk.get("timings"):
                        timings = chunk["timings"]
                    if chunk.get("usage"):
                        usage = chunk["usage"]
                    for choice in chunk.get("choices") or []:
                        delta = choice.get("delta") or {}
                        piece = delta.get("content") or ""
                        reason = delta.get("reasoning_content") or ""
                        if (piece or reason) and ttft is None:
                            ttft = time.perf_counter() - started
                        if piece:
                            content_parts.append(piece)
                        if reason:
                            reasoning_parts.append(reason)
                        if choice.get("finish_reason"):
                            finish = choice["finish_reason"]
            except (requests.RequestException, OSError) as exc:
                # zerwane połączenie w trakcie streamu (np. serwer ubity przez OOM) — to błąd infrastruktury
                raise LLMError(f"przerwany stream z {self.base_url}: {type(exc).__name__}: {exc}") from exc
            # UWAGA (wada #46): strumień może się skończyć BEZ wyjątku i BEZ sygnału
            # końca — serwer zamyka połączenie w połowie generowania. `requests`
            # kończy wtedy iterację normalnie, więc odpowiedź wracała jako poprawna:
            #   text='To jest urwane', finish_reason=None
            # Taka odpowiedź wchodziła do MIANOWNIKA jako „model odpowiedział
            # i nie trafił” (answered_tasks=1, model_errors=0), choć serwer nie
            # dokończył generowania. To zaniża wynik modelu z powodu infrastruktury.
            # Sygnał zakończenia: `finish_reason` ALBO `[DONE]` ALBO `usage`.
            if content_parts and finish is None and not koniec_done and not usage and not timings:
                raise LLMError(
                    f"przerwany stream z {self.base_url}: serwer zakończył bez finish_reason "
                    f"ani [DONE] (odebrano {len(content_parts)} fragmentów, "
                    f"{sum(len(p) for p in content_parts)} znaków)")

        wall = time.perf_counter() - started
        # LM Studio (i inne serwery OpenAI-compatible) nie zwracają natywnych `timings`.
        # Wtedy liczymy tok/s z zegara: TTFT mierzymy po stronie klienta, a decode
        # = (wygenerowane tokeny - 1) / (wall - TTFT). To szacunek, nie pomiar silnika.
        est = {}
        if not timings and not usage and stream and content_parts:
            # serwer nie podał usage — zliczamy odebrane fragmenty jako przybliżenie tokenów
            usage = {"completion_tokens": len(content_parts), "estimated": True}
        if not timings and usage:
            n_out = usage.get("completion_tokens")
            if n_out and wall > 0:
                est["predicted_n"] = n_out
                est["prompt_n"] = usage.get("prompt_tokens")
                if ttft is not None and wall > ttft + 1e-6 and n_out > 1:
                    est["predicted_per_second"] = round((n_out - 1) / (wall - ttft), 2)
                if usage.get("prompt_tokens") and ttft:
                    est["prompt_per_second"] = round(usage["prompt_tokens"] / ttft, 2)
        prefill_tps = timings.get("prompt_per_second") or est.get("prompt_per_second")
        decode_tps = timings.get("predicted_per_second") or est.get("predicted_per_second")
        estimate_source = "szacunek_fragmenty_zegar" if usage.get("estimated") else "szacunek_usage_zegar"
        metric_sources = {
            "prefill_tps": ("serwer_timings" if timings.get("prompt_per_second") else estimate_source)
                           if prefill_tps is not None else None,
            "decode_tps": ("serwer_timings" if timings.get("predicted_per_second") else estimate_source)
                          if decode_tps is not None else None,
        }
        return LLMResponse(
            text="".join(content_parts),
            reasoning="".join(reasoning_parts),
            finish_reason=finish,
            prompt_tokens=timings.get("prompt_n") or est.get("prompt_n"),
            predicted_tokens=timings.get("predicted_n") or est.get("predicted_n"),
            prefill_tps=prefill_tps,
            decode_tps=decode_tps,
            prefill_s=(timings.get("prompt_ms") or None) and timings["prompt_ms"] / 1000.0,
            decode_s=(timings.get("predicted_ms") or None) and timings["predicted_ms"] / 1000.0,
            wall_s=wall,
            ttft_s=ttft if ttft is not None else (timings.get("prompt_ms") or 0) / 1000.0 if timings else None,
            usage=usage,
            raw_meta={
                "timings": timings,
                "request_max_tokens": payload["max_tokens"],
                "stream_error_event": stream_error_event,
                "throughput_metric_sources": metric_sources,
                "ttft_from": "stream" if ttft is not None else ("timings" if timings else "brak"),
                "throughput_source": (
                    "serwer (timings)" if timings
                    else ("szacunek z zegara (tokeny z usage)" if est and not usage.get("estimated")
                          else "przybliżenie (liczba fragmentów streamu)" if est
                          else "brak")
                ),
                "tokens_estimated": bool(usage.get("estimated")),
            },
        )

    def _error_hint(self, resp, model: str) -> str:
        """Czytelny komunikat, gdy serwer odrzuci nazwę modelu.

        Najczęstsza pomyłka przy LM Studio: `name` w YAML ≠ `id` wystawiane przez serwer.
        """
        base = f"HTTP {resp.status_code} z {self.base_url}: {resp.text[:300]}"
        body = ""
        try:
            body = json.dumps(resp.json()).lower()
        except Exception:
            body = (resp.text or "").lower()
        if resp.status_code in (400, 404) and model.lower() in body:
            served = ""
            try:
                r = self._session.get(f"{self.base_url}/v1/models", timeout=5)
                if r.ok:
                    ids = [m.get("id") for m in r.json().get("data", [])]
                    key = model.lower().split("-v")[0][:6]
                    same = [i for i in ids if i and i.lower().startswith(key)]
                    served = f"\n    Dostępne (podobne): {same or ids[:8]}"
            except Exception:
                pass
            return (f"{base}\n>>> Serwer nie zna modelu '{model}'. Ustaw w YAML "
                    f"`model_id:` na dokładne id z /v1/models.{served}")
        return base

    def reset_context(self, timeout_s: float = 10.0) -> dict[str, Any]:
        """Próbuje wyczyścić sloty i zwraca deklarowaną diagnostykę serwera.

        Gdy serwer jest rozpoznany jako llama.cpp, próbuje `/slots/{id}?action=erase`
        i dodatkowego żądania `/completion` z `cache_prompt: false`. Odpowiedź
        serwera nie jest niezależnym dowodem wymazania pamięci. Historyczne pole
        `cache_reset` oznacza tylko otrzymanie rozpoznawalnej odpowiedzi na
        dodatkowe `/completion`, nie potwierdzenie usunięcia KV ani tego, że
        nowe żądanie nie zmieni cache. W trybie innych serwerów brak deklaracji
        erase; wybór endpointu i `chat` nie potwierdzają izolacji KV.
        """
        info: dict[str, Any] = {"slots_erased": 0, "slots_total": None,
                                "slots_erase_confirmed": False,
                                "cache_reset": False, "methods": []}

        # Serwer OpenAI-compatible (LM Studio) nie ma ani /slots, ani /props, ani /completion.
        # Pytanie go o nie za każdym zadaniem to 2 x [ERROR] w jego logu i strata ~20 ms.
        # Sprawdzamy RAZ na przebieg i zapamiętujemy wniosek.
        if self._rodzaj_serwera() != "llama.cpp":
            info["unsupported"] = (
                "serwer nie został rozpoznany jako llama.cpp: brak potwierdzenia erase KV. "
                "Nowa rozmowa bez historii nie potwierdza izolacji; wysłanie i obsługa "
                "cache_prompt zależą od endpointu i serwera."
            )
            return info

        props = self.props()
        total = props.get("total_slots")
        if type(total) is int and total > 0:
            info["slots_total"] = total
            for slot_id in range(total):
                for action in ("erase", "reset"):
                    try:
                        r = self._session.post(
                            f"{self.base_url}/slots/{slot_id}?action={action}", timeout=timeout_s
                        )
                        if r.ok:
                            try:
                                body = r.json()
                            except (ValueError, TypeError, AttributeError):
                                body = None
                            # Dokumentowany kontrakt erase: {id_slot, n_erased}.
                            # Sam HTTP 200, w tym {error: ...}, nie potwierdza erase.
                            if (isinstance(body, dict) and not body.get("error")
                                    and type(body.get("id_slot")) is int
                                    and body["id_slot"] == slot_id
                                    and type(body.get("n_erased")) is int
                                    and body["n_erased"] >= 0):
                                info["slots_erased"] += 1
                                info["methods"].append(f"/slots/{slot_id}?action={action}")
                                break
                    except requests.RequestException:
                        continue
        info["slots_erase_confirmed"] = bool(
            info["slots_total"] and info["slots_erased"] == info["slots_total"])
        if not info["slots_erase_confirmed"]:
            info["unsupported"] = "brak potwierdzenia erase wszystkich slotów"
        # Historyczne uzupełnienie: /completion prosi o brak ponownego użycia
        # cache, lecz samo nie dowodzi usunięcia KV ani niezmienności cache.
        # UWAGA: LM Studio na nieznane endpointy odpowiada 200 z {"error": ...} — sam
        # status 200 NIE znaczy, że cokolwiek wyczyszczono. Sprawdzamy treść.
        try:
            r = self._session.post(
                f"{self.base_url}/completion",
                json={"prompt": "", "n_predict": 0, "cache_prompt": False, "temperature": 0.0},
                timeout=timeout_s,
            )
            if r.ok:
                body = {}
                try:
                    body = r.json() or {}
                except ValueError:
                    pass
                if isinstance(body, dict) and body.get("error"):
                    info["unsupported"] = str(body["error"])[:200]
                elif isinstance(body, dict) and ("content" in body or "tokens_predicted" in body or "timings" in body):
                    info["cache_reset"] = True
                    info["methods"].append("/completion cache_prompt=false")
                else:
                    info["unsupported"] = "odpowiedź bez treści /completion"
        except requests.RequestException:
            pass
        return info

    def _v0_chat(
        self,
        model: str,
        messages: list[dict[str, str]],
        max_tokens: int,
        temperature: float,
        seed: int | None,
        stop: list[str] | None,
        json_schema: dict | None = None,
    ) -> LLMResponse:
        """Natywne `/api/v0/chat/completions` LM Studio — źródło PRAWDZIWYCH statystyk.

        Dlaczego nie wystarczy `/v1/chat/completions`:
          * `stats` jest tam **pustym obiektem** (LM Studio celowo: to endpoint
            zgodności z OpenAI, a OpenAI takiego pola nie ma),
          * w trybie stream `usage` i `stats` nie przychodzą wcale (znany problem
            lmstudio-ai/lmstudio-bug-tracker#676),
        więc tok/s trzeba było liczyć z zegara klienta — to szacunek, który zaniża
        wynik o narzut HTTP i kolejkowanie.

        Tutaj `stats.tokens_per_second` i `stats.time_to_first_token` pochodzą
        z silnika (llama.cpp pod spodem), a `usage.completion_tokens` to dokładna
        liczba tokenów **po tokenizerze modelu**, nie liczba fragmentów streamu.

        Streaming jest wspierany, ale statystyki przychodzą tylko w trybie bez
        streamu — dlatego domyślnie wołamy bez streamu, gdy zależy nam na pomiarze
        (warstwa `speed`); dla jakości szybkość nie jest przedmiotem pomiaru.
        """
        payload: dict[str, Any] = {
            "model": model,
            "messages": messages,
            "max_tokens": max_tokens,
            "temperature": temperature,
            "stream": False,
        }
        if seed is not None:
            payload["seed"] = seed
        if stop:
            payload["stop"] = stop
        if json_schema:
            payload["response_format"] = {
                "type": "json_schema",
                "json_schema": {"name": "answer", "schema": json_schema, "strict": False},
            }

        started = time.perf_counter()
        try:
            r = self._session.post(f"{self.base_url}/api/v0/chat/completions",
                                   json=payload, timeout=self.timeout)
        except requests.RequestException as exc:
            raise LLMError(f"brak połączenia z {self.base_url}: {type(exc).__name__}: {exc}") from exc
        wall = time.perf_counter() - started
        if not r.ok:
            raise LLMError(self._error_hint(r, model))

        try:
            data = r.json()
        except ValueError as exc:
            raise LLMError(f"niepoprawny JSON z /api/v0: {r.text[:200]}") from exc
        if isinstance(data, dict) and data.get("error"):
            raise LLMError(str(data["error"])[:300])

        choice = (data.get("choices") or [{}])[0]
        msg = choice.get("message") or {}
        content = msg.get("content") or ""
        reasoning = msg.get("reasoning_content") or msg.get("reasoning") or ""
        usage = data.get("usage") or {}
        stats = data.get("stats") or {}

        n_out = usage.get("completion_tokens")
        tps = stats.get("tokens_per_second")
        ttft = stats.get("time_to_first_token")
        gen = stats.get("generation_time")
        prefill_tps = (usage.get("prompt_tokens") / ttft) if (ttft and usage.get("prompt_tokens")) else None

        return LLMResponse(
            text=content,
            reasoning=reasoning,
            finish_reason=choice.get("finish_reason"),
            prompt_tokens=usage.get("prompt_tokens"),
            predicted_tokens=n_out,
            # UWAGA: to są wartości Z SILNIKA, nie szacunek klienta
            decode_tps=tps,
            prefill_tps=prefill_tps,
            decode_s=gen,
            wall_s=wall,
            ttft_s=ttft,
            usage={**usage, "source": "lmstudio-v0", "estimated": False},
            raw_meta={
                "timings": {"source": "lmstudio-api-v0", **stats},
                "throughput_metric_sources": {
                    "prefill_tps": "lmstudio_usage_ttft" if prefill_tps is not None else None,
                    "decode_tps": "lmstudio_stats" if tps is not None else None,
                },
                "ttft_from": "lmstudio stats",
                "throughput_source": "serwer (LM Studio /api/v0 stats)",
                "tokens_estimated": False,
                "gen_time_s": gen,
                "stop_reason": stats.get("stop_reason"),
            },
        )

    def tokenize_count(self, text: str, model: str | None = None) -> int | None:
        """Dokładna liczba tokenów tekstu wg tokenizera modelu (`/api/v0/…`).

        Do czego: gdy serwer NIE poda `usage` (np. stream w LM Studio), można
        policzyć tokeny wyjściowe **naprawdę**, zamiast liczyć fragmenty streamu
        albo zgadywać ze znaków. Wymaga natywnego API LM Studio.

        llama.cpp ma podobny endpoint `/tokenize` — tu go nie używamy, bo wymaga
        `add_special` i zwraca inny format; dla llama-server i tak mamy `timings`.
        """
        if not text:
            return 0
        try:
            payload: dict[str, Any] = {"input": text}
            if model:
                payload["model"] = model
            r = self._session.post(f"{self.base_url}/api/v0/tokenize", json=payload, timeout=15)
            if not r.ok:
                return None
            data = r.json()
        except Exception:
            return None
        tokens = data.get("tokens") if isinstance(data, dict) else None
        if isinstance(tokens, list):
            return len(tokens)
        return None

    def _completion_raw(
        self,
        model: str,
        messages: list[dict[str, str]],
        max_tokens: int,
        temperature: float,
        seed: int | None,
        stop: list[str] | None,
    ) -> LLMResponse:
        """Natywny /completion: aplikuje szablon czatu serwera, nie wymaga -c ani szablonu w kliencie."""
        payload: dict[str, Any] = {
            "model": model,
            "messages": messages,
            "max_tokens": max_tokens,
            "temperature": temperature,
            "stream": False,
        }
        if seed is not None:
            payload["seed"] = seed
        if stop:
            payload["stop"] = stop
        started = time.perf_counter()
        try:
            resp = self._session.post(f"{self.base_url}/completion", json=payload, timeout=self.timeout)
        except requests.RequestException as exc:
            raise LLMError(f"Blad polaczenia z {self.base_url}: {exc}") from exc
        if resp.status_code >= 400:
            raise LLMError(f"HTTP {resp.status_code} z {self.base_url}: {resp.text[:400]}")
        # Serwer potrafi zwrócić 200 z HTML-em (proxy, captive portal) albo pustym
        # ciałem. Wcześniej leciał surowy `ValueError: Expecting value: line 1...`
        # bez informacji, KTÓRY endpoint i co przyszło — a to jedyne miejsce
        # w kliencie bez tej ochrony (pozostałe mają `try` wokół `.json()`).
        try:
            data = resp.json()
        except ValueError as exc:
            raise LLMError(f"/completion zwrócił nie-JSON ({resp.status_code}): "
                           f"{resp.text[:200]!r}") from exc
        if not isinstance(data, dict):
            raise LLMError(f"/completion zwrócił {type(data).__name__}, oczekiwano obiektu: "
                           f"{str(data)[:200]}")
        timings = data.get("timings") or {}
        return LLMResponse(
            text=data.get("content") or "",
            finish_reason=data.get("stop_type"),
            prompt_tokens=timings.get("prompt_n"),
            predicted_tokens=timings.get("predicted_n"),
            prefill_tps=timings.get("prompt_per_second"),
            decode_tps=timings.get("predicted_per_second"),
            prefill_s=(timings.get("prompt_ms") or None) and timings["prompt_ms"] / 1000.0,
            decode_s=(timings.get("predicted_ms") or None) and timings["predicted_ms"] / 1000.0,
            wall_s=time.perf_counter() - started,
            ttft_s=(timings.get("prompt_ms") or 0) / 1000.0 if timings else None,
            raw_meta={"timings": timings, "endpoint": "/completion"},
        )


class ProcessLoadSampler(threading.Thread):
    """Probkuje zuzycie CPU/RAM procesow llama-* w trakcie generacji."""

    def __init__(self, interval: float = 0.2, match: str = "llama"):
        super().__init__(daemon=True)
        self.interval = interval
        self.match = match
        self.samples: list[dict[str, float]] = []
        # Thread w CPython <= 3.12 ma metodę `_stop()`; nie zasłaniaj jej.
        self._stop_event = threading.Event()

    def run(self) -> None:
        import os
        import subprocess

        # `ps -eo ...` jest tylko na POSIX. Na Windows nie ma czym próbkować bez
        # dodatkowej zależności (psutil), więc nie udajemy pomiaru — zwracamy None.
        if os.name != "posix":
            return

        try:
            nproc = max(1, len(os.sched_getaffinity(0)))
        except (AttributeError, OSError):
            nproc = max(1, os.cpu_count() or 1)
        while not self._stop_event.is_set():
            try:
                out = subprocess.run(
                    ["ps", "-eo", "pcpu,pmem,rss,comm"],
                    capture_output=True,
                    text=True,
                    timeout=5,
                ).stdout
                cpu = 0.0
                rss_mb = 0.0
                matches = 0
                for line in out.splitlines()[1:]:
                    parts = line.split(None, 3)
                    if len(parts) != 4:
                        continue
                    pcpu, pmem, rss, comm = parts
                    if self.match in comm.lower() or "llama" in comm.lower():
                        try:
                            process_cpu = float(pcpu)
                            process_rss = float(rss) / 1024.0
                        except ValueError:
                            continue
                        cpu += process_cpu
                        rss_mb = max(rss_mb, process_rss)
                        matches += 1
                # Brak rozpoznanego procesu to brak pomiaru, nie 0% CPU.
                if matches:
                    self.samples.append({"cpu_pct": cpu, "rss_mb": rss_mb, "nproc": float(nproc)})
            except Exception:
                pass
            self._stop_event.wait(self.interval)

    def stop(self) -> dict[str, float | None]:
        self._stop_event.set()
        self.join(timeout=5)
        if not self.samples:
            return {"cpu_pct_median": None, "rss_mb_max": None}
        from statistics import median
        return {
            "cpu_pct_median": median(s["cpu_pct"] for s in self.samples),
            "rss_mb_max": max(s["rss_mb"] for s in self.samples),
        }
