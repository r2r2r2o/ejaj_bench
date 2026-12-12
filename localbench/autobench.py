"""autobench: znajdz modele GGUF -> uruchom llama-server -> przetestuj -> zamknij -> raport.

Uzycie (Windows):
    python -m localbench autobench ^
      --models-dir "C:\\Users\\Archilmstudio\\models" ^
      --base-args "-ngl 99 -ncmoe 40 -fa 1 -b 4096 -ub 2048 -c 49152 -t 6" ^
      --layers speed quality
"""
from __future__ import annotations

import os
import subprocess
import time
from typing import Any

from . import __version__
from .client import LLMClient
from .config import Settings, settings_snapshot
from .answers_report import write_csv, write_details
from .report import console_summary, save_json, write_markdown
from .runner import host_info
from .server_ctl import (
    BenchManagedArgumentError,
    clean_name,
    default_server_bin,
    derive_params,
    find_ggufs,
    free_port,
    read_budget,
    run_one_bench,
    start_server,
    stop_server,
    validate_bench_args,
    validate_bench_layers,
    wait_healthy,
    write_budget,
)
from .util import latest_enabled, now_stamp, unique_file_components


def _flatten_args(values: list[str], *, preserve_settings: bool = True) -> list[str]:
    """Rozwijaj grupowane opcje, lecz nie niszcz osobnej ścieżki settings.

    `--settings-file` jako osobna opcja lub `--settings-file=...` zachowuje
    surową ścieżkę jako jeden argument; jawne cytowanie shlex nadal działa.
    Pozostałe grupowane argumenty pozostają interpretowane przez shlex.
    """
    import re
    import shlex

    def settings_flag(flag: str) -> bool:
        return preserve_settings and flag.startswith("--s") and "--settings-file".startswith(flag)

    def unquote_one(value: str) -> str:
        if value.startswith(("'", '"')):
            try:
                parts = shlex.split(value)
            except ValueError:
                parts = []  # cudzysłów może być rzeczywistym znakiem nazwy
            if len(parts) == 1:
                return parts[0]
        # Bez cytowania nie da się rozróżnić części ścieżki od kolejnej opcji.
        if re.search(r"\s--[A-Za-z]", value):
            raise BenchManagedArgumentError(
                "niejednoznaczna ścieżka --settings-file w --bench-args; "
                "podaj opcje jako osobne argumenty lub jawnie zacytuj ścieżkę")
        return value

    out: list[str] = []
    expects_settings = False
    for value in values or []:
        if expects_settings and not value.startswith("--"):
            out.append(unquote_one(value))
            expects_settings = False
            continue
        expects_settings = False
        flag, sep, arg = value.partition("=")
        if sep and settings_flag(flag):
            out.append(flag + "=" + unquote_one(arg))
            continue
        parts = shlex.split(value)
        out.extend(parts)
        expects_settings = bool(parts and settings_flag(parts[-1]))
    return out


def _yaml_quote(value: str) -> str:
    return '"' + str(value).replace("\\", "\\\\").replace('"', '\\"') + '"'


def _merge(existing: list[dict], new: dict | None, stub: dict) -> list[dict]:
    """Podmienia wpis o tej samej nazwie; jesli przebieg sie nie udal, zostawia stub z bledem."""
    name = stub["name"]
    out = [m for m in existing if m.get("name") != name]
    if new is None:
        out.append(stub)
    elif new.get("name") != name:
        # Nie łącz nazwy innego modelu z konfiguracją modelu z planu.
        failed = dict(stub)
        failed["errors"] = [f"benchmark zwrócił inny model: {new.get('name')!r}; oczekiwano {name!r}"]
        out.append(failed)
    else:
        merged = dict(new)
        # Stub podaje wartości zastępcze; pierwszeństwo ma konfiguracja,
        # którą zapisało dziecko. Nie mutujemy też jego słownika config.
        merged["config"] = {**stub.get("config", {}), **(new.get("config") or {})}
        merged["attempts"] = stub.get("attempts")
        out.append(merged)
    return out


def _stub(name: str, model, flags_text: str, error: str, log_snippet: str = "") -> dict:
    return {
        "name": name,
        "config": {
            "base_url": None,
            "model_id": name,
            "source": f"{model.arch or '?'} · {model.size_gb} GB · {flags_text}",
            "file": model.path,
            "server_args": flags_text,
            "skip_quality": False,
            "skip_swe": False,
        },
        "speed": None,
        "quality": None,
        "swe": None,
        "server": None,
        "errors": [error],
        "log_tail": log_snippet[-1500:],
        "timings": {"total_s": None},
        "attempts": None,
    }


def autobench(
    models_dir: str,
    base_args: str | None,
    llama_server: str | None,
    layers: list[str],
    outdir: str,
    settings: Settings,
    *,
    timeout_s: int = 600,
    bench_args: list[str] | None = None,
    threads: int | None = None,
    ctx: int | None = None,
    only: list[str] | None = None,
    limit: int | None = None,
    keep_servers: bool = False,
    skip_loaded: bool = True,
    dry_run: bool = False,
    extra_server_args: list[str] | None = None,
) -> dict:
    bench_args = _flatten_args(bench_args)
    # Odmowa przed skanowaniem i uruchomieniem jakiegokolwiek serwera.
    validate_bench_args(bench_args)
    validate_bench_layers(layers)
    if settings.reasoning_effort is not None and not any(
        arg.startswith("--s") and "--settings-file".startswith(arg.partition("=")[0])
        for arg in bench_args
    ):
        # Wywołanie z Pythona może podać Settings bez pliku dla dziecka.
        bench_args.insert(0, f"--reasoning-effort={settings.reasoning_effort}")
    extra_server_args = _flatten_args(extra_server_args, preserve_settings=False)

    if not os.path.isdir(models_dir):
        raise FileNotFoundError(f"Katalog z modelami nie istnieje: {models_dir}")

    print(f"Skanuję {models_dir} (z podkatalogami)...")
    found = find_ggufs(models_dir)
    if only:
        # Wada #42: dopasowanie było DOKŁADNE (`wanted & {…}`). `--only Mistral`
        # na pliku `Mistral-7B.Q4_K_M.gguf` nie znajdowało nic i kończyło się
        # komunikatem „Nie znaleziono żadnych plików .gguf w podanym katalogu” —
        # mimo że plik istnieje i `autobench` bez `--only` go widzi. Użytkownik
        # dostawał informację o KATALOGU, a problem był we FILTRZE.
        # Teraz: najpierw dokładnie, potem po fragmencie (bez rozróżniania wielkości).
        wanted = [o.lower() for o in only]
        dokladne, czesciowe = [], []
        for m in found:
            nazwy = {m.stem.lower(), clean_name(m).lower(), os.path.basename(m.path).lower()}
            if any(w in nazwy for w in wanted):
                dokladne.append(m)
            elif any(w in nazwa for w in wanted for nazwa in nazwy):
                czesciowe.append(m)
        found = dokladne + czesciowe
        if not found:
            widoczne = sorted({clean_name(m) for m in find_ggufs(models_dir)})
            raise FileNotFoundError(
                f"Żaden plik .gguf nie pasuje do --only {only}. "
                f"W katalogu są: {widoczne[:12]}" + (" …" if len(widoczne) > 12 else ""))
    if limit:
        found = found[:limit]
    if not found:
        raise FileNotFoundError("Nie znaleziono żadnych plików .gguf w podanym katalogu.")

    print(f"Znaleziono {len(found)} model(i):")
    plan: list[tuple[Any, str, Any]] = []
    used_names: set[str] = set()
    for model in found:
        name = clean_name(model)
        while name in used_names:
            name = f"{name}-2"
        used_names.add(name)
        params = derive_params(model, base_args, threads=threads, ctx=ctx)
        plan.append((model, name, params))
        kind = "MoE" if model.is_moe else "gęsty"
        extra = ""
        if model.shards:
            extra = f", shardy: {len(model.shards)}"
        if model.parse_error:
            extra += f", metadane: {model.parse_error[:60]}"
        print(f"  - {name:<40} {model.size_gb:>6.2f} GB  {kind:<6} {model.arch or '?':<12} {params.as_text()}{extra}")

    if dry_run:
        print("\n(dry-run) Nie uruchamiam serwerów.")
        return {"models": [], "plan": [{"name": n, "path": m.path, "args": p.as_text()} for m, n, p in plan]}

    try:
        binary = llama_server or default_server_bin()
    except FileNotFoundError as exc:
        raise SystemExit(str(exc))
    print(f"\nllama-server: {binary}")

    # YAML istniejącego serwera i YAML startowanego używają różnych wzorów:
    # model-{slug}.yaml i model-{idx:02d}.yaml. Rezerwujemy wszystkie indeksy,
    # bo przed przebiegiem nie wiadomo, które serwery będą już uruchomione.
    # To tylko odróżnienie nazw wewnątrz tej listy, nie rezerwacja plików.
    numeric_slugs = [f"{i:02d}" for i in range(1, len(plan) + 1)]
    file_slugs = unique_file_components(
        numeric_slugs + [_slug(name) for _, name, _ in plan])[len(numeric_slugs):]
    slug_by_name = {name: slug for (_, name, _), slug in zip(plan, file_slugs)}
    results_dir = os.path.join(outdir, "przebiegi")
    os.makedirs(results_dir, exist_ok=True)
    budget_path = os.path.join(results_dir, "budget.json")
    budget = read_budget(budget_path)
    budget.setdefault("total_s", 0.0)
    budget.setdefault("models_done", 0)
    budget.setdefault("per_model", {})

    merged_models: list[dict] = []
    # każdy uruchomiony serwer trafia tu, żeby dało się go ZAWSZE zamknąć (także po Ctrl+C)
    started_procs: list[tuple[subprocess.Popen, int]] = []
    # serwery, które mają PRZEŻYĆ koniec przebiegu (--keep-servers). `finally` zamyka
    # wszystko z `started_procs` — bez tego wyjątku flaga `--keep-servers` była niweczona
    # własnym sprzątaniem ("serwer zostaje uruchomiony" -> chwilę później "zamykam serwer").
    kept_procs: list[tuple[subprocess.Popen, int]] = []
    started = time.strftime("%Y-%m-%d %H:%M:%S")
    running_server = _scan_running_servers() if skip_loaded else None
    if running_server:
        print(f"Wykryto działający serwer: {running_server} (modele już załadowane nie będą restartowane)")

    try:
      for idx, (model, name, params) in enumerate(plan, 1):
          flags = params.to_flags()
          flags_text = params.as_text()
          print("\n" + "=" * 78)
          print(f"[{idx}/{len(plan)}] {name}")
          print(f"  plik: {model.path}")
          print(f"  flagi: {flags_text}")
          if params.reasons:
              print(f"  dlaczego: {'; '.join(params.reasons)}")

          # Niepewnej tożsamości nie wolno traktować ani jako dopasowania,
          # ani jako zgody na uruchomienie drugiego serwera.
          match = _server_has_model(running_server, model.path) if skip_loaded else False
          if match is None:
              error = (f"Nie można ustalić tożsamości modelu na {running_server}; "
                       "pomijam podłączenie i start serwera dla tego modelu")
              print(f"  !! {error}")
              merged_models = _merge(merged_models, None, _stub(name, model, flags_text, error))
              _save_progress(outdir, started, layers, settings, merged_models)
              continue

          # model juz zaladowany (np. Twoj Qwen na 8080)? — nie zabijaj go, tylko podepnij sie
          if match:
              print(f"  ten model już działa na {running_server} — podpinam się bez restartu")
              entry = _bench_existing(running_server, name, model, flags_text, layers, outdir, results_dir, bench_args,
                                      file_slug=slug_by_name[name])
              merged_models = _merge(
                  merged_models, entry,
                  _stub(name, model, flags_text,
                        "benchmark nie zwrócił wyników z już działającego serwera"),
              )
              _save_progress(outdir, started, layers, settings, merged_models)
              continue

          port = free_port(18080)
          base_url = f"http://127.0.0.1:{port}"
          t0 = time.time()
          proc, log_path, cmd = start_server(binary, model.path, port, flags, extra_server_args)
          started_procs.append((proc, port))
          print(f"  start serwera (PID {proc.pid}, port {port})...")
          ok, err = wait_healthy(base_url, timeout_s=timeout_s, proc=proc, log_path=log_path)
          if not ok:
              print(f"  !! serwer nie wstał: {err.splitlines()[0] if err else '?'}")
              stop_server(proc, port)
              merged_models = _merge(merged_models, None, _stub(name, model, flags_text, err or "serwer nie wstał"))
              _save_progress(outdir, started, layers, settings, merged_models)
              continue
          load_s = round(time.time() - t0, 1)
          print(f"  gotowy po {load_s} s")

          # szybka diagnostyka serwera
          client = LLMClient(base_url, timeout=settings.timeout_s,
                             reasoning_effort=settings.reasoning_effort)
          info = client.server_info()
          n_ctx = info.get("n_ctx")
          print(f"  serwer: n_ctx={n_ctx} sloty={info.get('total_slots')} build={info.get('build')}")
          if isinstance(n_ctx, int) and isinstance(params.ctx, int) and n_ctx < params.ctx * 0.9:
              print(f"  uwaga: serwer ma mniejszy kontekst niż -c {params.ctx} (n_ctx={n_ctx}) — "
                    f"to normalne, gdy llama.cpp dzieli kontekst między sloty")

          # krotki probe: czy w ogole generuje
          probe_ok, probe_err = _probe(client, name)
          if not probe_ok:
              print(f"  !! model nie generuje: {probe_err}")
              stop_server(proc, port)
              stub = _stub(name, model, flags_text, f"probe nieudany: {probe_err}", _tail(log_path))
              stub["load_s"] = load_s
              merged_models = _merge(merged_models, None, stub)
              _save_progress(outdir, started, layers, settings, merged_models)
              continue

          # właściwy benchmark — w podprocesie (izolacja), potem twarde zamkniecie serwera
          models_file = os.path.join(outdir, f"model-{idx:02d}.yaml")
          with open(models_file, "w", encoding="utf-8") as fh:
              fh.write(
                  f"models:\n  - name: {_yaml_quote(name)}\n    base_url: {_yaml_quote(base_url)}\n"
                  f"    source: {_yaml_quote((model.meta_name or model.arch or '') + ' · ' + str(model.size_gb) + ' GB')}\n"
                  f"    file: {_yaml_quote(model.path)}\n    server_args: {_yaml_quote(flags_text)}\n"
              )
          try:
              entry = run_one_bench(models_file, results_dir, layers, bench_args)
          except KeyboardInterrupt:
              print("\n  przerwano — zamykam serwer i zapisuję dotychczasowe wyniki")
              stop_server(proc, port, base_url)
              stub = _stub(name, model, flags_text, "przerwano przez użytkownika (Ctrl+C)", _tail(log_path))
              stub["load_s"] = load_s
              merged_models = _merge(merged_models, None, stub)
              _save_progress(outdir, started, layers, settings, merged_models)
              break
          err_tail = _tail(log_path) if entry is None else ""
          if keep_servers:
              kept_procs.append((proc, port))
              print(f"  serwer zostaje uruchomiony na {base_url} (--keep-servers)")
          else:
              stop_server(proc, port, base_url)
              print("  serwer zatrzymany")

          stub = _stub(name, model, flags_text, "benchmark nie zwrócił wyników", err_tail)
          stub["load_s"] = load_s
          merged_models = _merge(merged_models, {**entry, "load_s": load_s} if entry else None, stub)
          _save_progress(outdir, started, layers, settings, merged_models)

          elapsed = time.time() - t0
          budget["total_s"] += elapsed
          budget["models_done"] += 1
          budget["per_model"][name] = {"total_s": round(elapsed, 1), "load_s": load_s}
          write_budget(budget_path, budget)

      # zapis koncowy
    except KeyboardInterrupt:
        print("\n!! przerwano (Ctrl+C) — zamykam uruchomione serwery...")
        raise
    finally:
        # sprzątanie: żaden serwer llama-server nie może zostać uruchomiony po zakończeniu
        # — poza tymi, o które użytkownik poprosił przez --keep-servers
        for proc, port in started_procs:
            if any(proc is kept for kept, _ in kept_procs):
                continue
            if proc.poll() is None:
                print(f"  zamykam serwer (PID {proc.pid}, port {port})...")
                stop_server(proc, port)
        if kept_procs:
            print("  serwery zachowane (--keep-servers): "
                  + ", ".join(f"PID {proc.pid} → port {port}" for proc, port in kept_procs))

    results = {"meta": _meta(started, layers, settings, merged_models), "models": merged_models}
    results["meta"]["finished"] = time.strftime("%Y-%m-%d %H:%M:%S")
    results["meta"]["host"] = host_info()
    print("\n" + "=" * 78)
    print("PODSUMOWANIE")
    print("=" * 78)
    print(console_summary(results))

    # osobne pliku wynikowe per model + plik zbiorczy
    result_slugs = unique_file_components([_slug(entry['name']) for entry in merged_models])
    for entry, file_slug in zip(merged_models, result_slugs):
        single = {"meta": results["meta"], "models": [entry]}
        stamp = now_stamp()
        save_json(single, os.path.join(results_dir, f"{file_slug}-{stamp}.json"))

    final_json, final_md, final_details, final_csv = _zapisz_wyniki(outdir, results)
    total_s = (results["meta"].get("elapsed_s") or budget.get("total_s") or 0)
    if total_s:
        print(f"\nŁączny czas przebiegu: {total_s / 60:.1f} min")
    print(f"JSON: {final_json}")
    print(f"Raport: {final_md}")
    print(f"Szczegóły (odpowiedzi per test): {final_details}")
    print(f"CSV (Excel): {final_csv}")
    return results


def _zapisz_wyniki(outdir: str, results: dict) -> tuple[str, str, str, str]:
    """Zapisuje komplet wyników z JEDNĄ sygnaturą czasową (+ opcjonalne `latest*`).

    Zwraca ścieżki do wypisania w konsoli. W przebiegach WSL kopie `latest*`
    nie powstają, więc zwracamy pliki z sygnaturą — wcześniej `CSV (Excel)`
    wskazywało wyłącznie na `latest-szczegoly.csv`, którego nie było.
    """
    stamp = now_stamp()
    json_path = os.path.join(outdir, f"bench-autobench-{stamp}.json")
    md_path = os.path.join(outdir, f"raport-autobench-{stamp}.md")
    details_path = os.path.join(outdir, f"szczegoly-{stamp}.md")
    csv_path = os.path.join(outdir, f"szczegoly-{stamp}.csv")
    save_json(results, json_path)
    write_markdown(results, md_path)
    write_details(results, details_path)
    write_csv(results, csv_path)
    if not latest_enabled():
        return json_path, md_path, details_path, csv_path
    save_json(results, os.path.join(outdir, "latest.json"))
    write_markdown(results, os.path.join(outdir, "latest.md"))
    write_details(results, os.path.join(outdir, "latest-szczegoly.md"))
    write_csv(results, os.path.join(outdir, "latest-szczegoly.csv"))
    return (os.path.join(outdir, "latest.json"),
            os.path.join(outdir, "latest.md"),
            os.path.join(outdir, "latest-szczegoly.md"),
            os.path.join(outdir, "latest-szczegoly.csv"))


# ------------------------------------------------------------------ pomocnicze
def _slug(name: str) -> str:
    return "".join(c if c.isalnum() or c in "-_." else "-" for c in name)[:60]


def _meta(started: str, layers: list[str], settings: Settings,
          models: list[dict] | None = None) -> dict:
    from .runspec import SCHEMA_VERSION, spec_ids_from_document
    from .sandbox_stamp import ensure_sandbox_status
    # (#10) `sandbox_status` także w autobenchu i w pliku progresu —
    # te pliki też są raportami i też muszą mieć wspólny mianownik.
    return ensure_sandbox_status({
        "app": "localbench-autobench",
        "schema_version": SCHEMA_VERSION,
        "run_spec_ids": sorted(spec_ids_from_document({"models": models or []})),
        "version": __version__,
        "started": started,
        "finished": None,
        "layers": layers,
        # (#89) Ten sam pełny obraz co w RunSpecu i runnerze — nie 6 wybranych pól.
        "settings": settings_snapshot(settings),
        "settings_schema": 1,
        "host": host_info(),
        "mode": "autobench (jeden serwer na raz)",
    })


def _save_progress(outdir: str, started: str, layers: list[str], settings: Settings, models: list[dict]) -> None:
    """Migawka progresu — w przebiegach WSL nie tworzymy `latest.json`."""
    if not latest_enabled():
        return
    save_json({"meta": _meta(started, layers, settings, models), "models": models},
              os.path.join(outdir, "latest.json"))


def _probe(client: LLMClient, name: str) -> tuple[bool, str | None]:
    try:
        resp = client.chat(name, [{"role": "user", "content": "Odpowiedz jednym słowem: pong"}],
                           max_tokens=16, temperature=0.0, stream=False)
        if not resp.text.strip() and not resp.reasoning.strip():
            return False, "pusta odpowiedź (sprawdź --chat-template / szablon w GGUF)"
        return True, None
    except Exception as exc:
        return False, str(exc)


def _scan_running_servers(ports: range | None = None) -> str | None:
    """Szuka dzialajacego llama-server w typowym zakresie portow (Twoj Qwen czesto na 8080)."""
    import requests

    for port in ports or range(8080, 8100):
        try:
            # 3xx także sygnalizuje zajęty endpoint, ale nie podążamy za nim;
            # weryfikacja /props później traktuje go jako nieustaloną tożsamość.
            r = requests.get(f"http://127.0.0.1:{port}/props", timeout=0.4,
                             allow_redirects=False)
            if r.ok:
                return f"http://127.0.0.1:{port}"
        except Exception:
            continue
    return None


def _server_has_model(base_url: str | None, model_path: str) -> bool | None:
    """Deklarowana zgodność ścieżki, różne nazwy GGUF lub nieustalone.

    True nie uwierzytelnia serwera ani zawartości pliku; None nie oznacza False.
    Ścieżki pozostają tekstem, bez rozwiązywania symlinków i obcych mountów.
    """
    import ntpath
    import requests

    if not base_url:
        return False
    try:
        # Nie ufamy przekierowaniu ani statusowi 3xx: requests.ok obejmuje 3xx.
        response = requests.get(f"{base_url}/props", timeout=2, allow_redirects=False)
        if not 200 <= response.status_code < 300:
            return None
        props = response.json()
    except Exception:
        return None
    if not isinstance(props, dict):
        return None
    served = props.get("model_path")

    def basename_if_absolute_gguf(path: object) -> str | None:
        if not isinstance(path, str) or not path or "\x00" in path:
            return None
        if not (path.startswith("/") or (ntpath.isabs(path) and ntpath.splitdrive(path)[0])):
            return None
        # Odwrotny ukośnik może być nazwą pliku w POSIX; nie normalizujemy go.
        if path.startswith("/") and "\\" in path:
            return None
        basename = path.replace("\\", "/").rsplit("/", 1)[-1]
        return basename if basename.lower().endswith(".gguf") else None

    served_name = basename_if_absolute_gguf(served)
    target_name = basename_if_absolute_gguf(model_path)
    if served_name is None or target_name is None:
        return None
    if served == model_path:
        return True
    if served_name.casefold() != target_name.casefold():
        return False
    return None


def _bench_existing(base_url: str, name: str, model, flags_text: str, layers: list[str],
                    outdir: str, results_dir: str, bench_args: list[str], *,
                    file_slug: str | None = None) -> dict | None:
    """Benchmark na JUZ dzialajacym serwerze (bez start/stop).

    `settings` nie jest tu potrzebne — do `run_one_bench` idzie podproces, ktory
    wczytuje konfiguracje sam. Wczesniej parametr byl w sygnaturze, ale wywolanie
    podawalo 8 argumentow zamiast 9, wiec kazde trafienie w te sciezke konczylo sie
    `TypeError` i przerwaniem calego autobench (dotad niewykryte, bo test konczyl
    sie na `dry_run`).
    """
    models_file = os.path.join(outdir, f"model-{file_slug if file_slug is not None else _slug(name)}.yaml")
    with open(models_file, "w", encoding="utf-8") as fh:
        fh.write(
            f"models:\n  - name: {_yaml_quote(name)}\n    base_url: {_yaml_quote(base_url)}\n"
            f"    source: {_yaml_quote('już uruchomiony · ' + str(model.size_gb) + ' GB')}\n"
            f"    file: {_yaml_quote(model.path)}\n    server_args: {_yaml_quote(flags_text)}\n"
        )
    return run_one_bench(models_file, results_dir, layers, bench_args)


def _tail(path: str, limit: int = 3000) -> str:
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as fh:
            return fh.read()[-limit:]
    except OSError:
        return ""
