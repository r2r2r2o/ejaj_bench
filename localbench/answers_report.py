"""Raport szczegolowy: dla kazdego modelu i kazdego testu - odpowiedz, poprawna odpowiedz, werdykt.

Dwa wyjscia:
  * Markdown (czytelny, z pelnymi odpowiedziami modeli)
  * CSV (do Excela / pandas - jedna linia = jeden test jednego modelu)
"""
from __future__ import annotations

import csv
import io
import os
import re
from typing import Any

from .sandbox_stamp import sandbox_status_lines, status_id


def _liczba(v, domyslna: float = 0.0) -> float:
    """Wartosc liczbowa z dowolnego zapisu (`0.5`, `"0.5"`, `"0,5"`).

    `build_rows` bierze `rec["score"]` z pliku wynikow, ktory bywa pisany recznie
    albo przez starsza wersje harnessu. `float(rec.get("score", 0.0))` rzucalo
    `TypeError: float() argument must be a string or a real number, not 'NoneType'`
    dla `"score": null` i wywalalo CALY raport szczegolowy (MD i CSV) wszystkich modeli.
    """
    if v is None:
        return domyslna
    if isinstance(v, str):
        try:
            v = float(v.replace(",", "."))
        except ValueError:
            return domyslna
    try:
        return float(v)
    except (TypeError, ValueError):
        return domyslna


def _verdict(score: float, record: dict | None = None) -> str:
    """Werdykt dla odpowiedzi — z rozróżnieniem POMINIĘCIA od błędu modelu.

    Wcześniej funkcja dostawała tylko `score`, więc zadanie pominięte z powodu
    braku narzędzia („POMINIĘTO: INFRASTRUKTURA: brak node w PATH”) dostawało
    **„❌ błędna”** — dokładnie tak samo jak odpowiedź, w której model napisał
    głupotę. To fałszywe zero: model odpowiedział poprawnie, a my nie mieliśmy
    czym sprawdzić. W przebiegu 20261112-045256 dotyczyło to 3 zadań `js-*`.

    Teraz rekord jest opcjonalnym drugim argumentem: jeśli niesie ślad pominięcia,
    werdykt mówi o środowisku, a nie o modelu.
    """
    if record:
        detail = str(record.get("detail") or "")
        if detail.startswith("POMINIĘTO") or "INFRASTRUKTURA" in detail[:80]:
            return "⏭️ pominięta (brak narzędzi)"
        if record.get("error"):
            return "⚠️ błąd serwera (nie oceniano)"
    if score >= 0.999:
        return "✅ poprawna"
    if score <= 0.001:
        return "❌ błędna"
    return f"🟡 częściowa ({score:.2f})"


def _fmt_answer(text: str, limit: int = 1600) -> str:
    text = (text or "").strip()
    if not text:
        return "_(pusta odpowiedź)_"
    if len(text) > limit:
        text = text[:limit] + "\n… (obcięto)"
    return text


def _reference(task: Any) -> str:
    if getattr(task, "solution", None):
        fence = {"code": "python", "sql": "sql", "cs": "csharp", "tf": "hcl", "ts": "ts"}.get(task.kind)
        if fence:
            return f"```{fence}\n{task.solution}\n```"
        return str(task.solution)
    return str(getattr(task, "expect", "") or "")


def build_rows(results: dict) -> list[dict]:
    """Splaszcza wyniki do listy wierszy: model x test."""
    from .tasks import get_tasks

    by_key = {t.key: t for t in get_tasks()}
    rows: list[dict] = []
    for model in results.get("models", []):
        quality = model.get("quality") or {}
        if not isinstance(quality, dict):
            # `quality: "..."` (uszkodzony wpis) wywalalo `.get("tasks")`
            quality = {}
        rekordy = quality.get("tasks") or []
        if not isinstance(rekordy, list):
            # `tasks: "tekst"` iterowalo po ZNAKACH — kazdy znak jako "rekord".
            rekordy = []
        for rec in rekordy:
            # `rec["key"]`/`model["name"]` bez zabezpieczenia wywalały CAŁY raport
            # szczegółowy na jednym niekompletnym wpisie (`KeyError`). Rekord bez
            # `key` nie ma jak trafić do wiersza „test” — pomijamy go zamiast
            # tracić raport wszystkich modeli.
            if not isinstance(rec, dict) or not rec.get("key"):
                continue
            task = by_key.get(rec["key"])
            rows.append({
                "model": model.get("name") or "?",
                "domain": rec.get("domain", task.domain if task else ""),
                "test": rec["key"],
                "title": rec.get("title", ""),
                "level": rec.get("level", task.level if task else ""),
                "score": _liczba(rec.get("score")),
                "verdict": _verdict(_liczba(rec.get("score")), rec),
                "answer": rec.get("answer", ""),
                "reference": _reference(task) if task else "",
                "detail": rec.get("detail", ""),
                "finish_reason": rec.get("finish_reason", ""),
                "tokens_out": rec.get("tokens_out"),
                "wall_s": rec.get("wall_s"),
            })
        _swe = model.get("swe") or {}
        if not isinstance(_swe, dict):
            _swe = {}
        _repos = _swe.get("repos") or []
        if not isinstance(_repos, list):
            _repos = []
        for repo in _repos:
            if not isinstance(repo, dict) or not repo.get("repo"):
                continue        # rekord bez nazwy repo nie da sie pokazac
            rows.append({
                "model": model.get("name") or "?",
                "domain": "mini-swe",
                "test": f"swe:{repo['repo']}",
                "title": f"mini-SWE: {repo['repo']}",
                "level": 3,
                # Wada #52: repo pominięte z powodu błędu serwera/modelu nie ma
                # OCENY — „❌ nie (0/0 testów)” twierdziło, że model poległ.
                "score": 0.0 if repo.get("error_infra") else (1.0 if repo["passed"] else 0.0),
                "verdict": ("⚠️ pominięte (błąd infrastruktury)" if repo.get("error_infra")
                            else ("✅ rozwiązane" if repo["passed"]
                                  else f"❌ nie ({repo['grade']['tests_passed']}/{repo['grade']['tests_total']} testów)")),
                "answer": ((repo.get("error") or "") if repo.get("error_infra")
                           else (repo.get("finish_summary") or "") + "\n\n" + (repo["grade"].get("output") or "")),
                "reference": "wszystkie ukryte testy pytest muszą przejść",
                "detail": f"kroki {repo['steps_used']}/{repo['steps_budget']}, testy {repo['grade']['tests_passed']}/{repo['grade']['tests_total']}",
                "finish_reason": "finished" if repo.get("finished") else "budget",
                "tokens_out": repo.get("tokens_out"),
                "wall_s": repo.get("wall_s"),
            })
    return rows


# Znaki, od których Excel/LibreOffice zaczyna traktować komórkę jak FORMUŁĘ.
# `=` oczywiście, ale też `+`, `-`, `@` (w nowszych wersjach) oraz tab/CR na starcie.
_CSV_FORMULA_PREFIX = ("=", "+", "-", "@", "\t", "\r", "\ufeff")


def _bezpieczna_komorka(v):
    """Wartość komórki CSV, która NIE wykona się jako formuła (wada #56).

    CSV z odpowiedziami modeli jest przeznaczony „do Excela / pandas”, a treść
    odpowiedzi pochodzi z MODELU — czyli z zewnątrz. Zmierzone: odpowiedź
    `=HYPERLINK("http://evil","klik")` lądowała w komórce dosłownie; po otwarciu
    pliku Excel wykonywał formułę (link, `cmd|…`, `+1+1`). To klasyczny CSV
    injection: plik wygląda niewinnie, a wykonuje treść dostarczoną przez model.
    Poprzedzamy apostrofem (standard OWASP); tylko dla wartości, które realnie
    zaczynają się od znaku formuły — liczb i zwykłego tekstu nie ruszamy.
    """
    if not isinstance(v, str):
        return v
    text = v.replace("\n", " ⏎ ")
    if text.startswith(_CSV_FORMULA_PREFIX):
        # SAMA LICZBA to nie formuła. „-2” i „+3” to normalne odpowiedzi modelu
        # (a arkusz i tak pokaże je jako liczbę); apostrof zmieniłby je w TEKST,
        # czyli zepsuł dane w pliku, który ma być „do Excela / pandas”.
        if re.fullmatch(r"[+-]?\d+(?:[.,]\d+)?", text.strip()):
            return text
        return "'" + text
    return text


def write_csv(results: dict, path: str) -> str:
    rows = build_rows(results)
    # (#10) Eksport CSV też niesie wspólny mianownik: `status_id` piaskownicy
    # w każdym wierszu, żeby plik wyrwany z kontekstu nie udawał porównywalności.
    meta = results.get("meta") if isinstance(results, dict) else None
    sbx = status_id(meta) or "brak-statusu"
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", encoding="utf-8-sig", newline="") as fh:
        writer = csv.DictWriter(
            fh,
            fieldnames=["model", "domain", "test", "title", "level", "score", "verdict",
                        "answer", "reference", "detail", "finish_reason", "tokens_out", "wall_s",
                        "sandbox_status"],
            delimiter=";",
        )
        writer.writeheader()
        for row in rows:
            dane = {k: _bezpieczna_komorka(v) for k, v in row.items()}
            dane["sandbox_status"] = _bezpieczna_komorka(sbx)
            writer.writerow(dane)
    return path


def write_details(results: dict, path: str, max_answer_chars: int = 1200,
                  only_wrong: bool = False, sort_by: str = "domain") -> str:
    """Raport Markdown z odpowiedziami modeli obok poprawnych odpowiedzi."""
    rows = build_rows(results)
    models = [m.get("name") or "?" for m in results.get("models", [])]
    meta = results.get("meta", {})

    lines: list[str] = []
    add = lines.append
    add("# Raport szczegółowy: odpowiedzi modeli na każde zadanie")
    add("")
    add(f"**Przebieg:** {meta.get('started', '?')} → {meta.get('finished', '?')}  ")
    add(f"**Modele:** {', '.join(f'`{m}`' for m in models)}  ")
    add(f"**Liczba testów na model:** {len({r['test'] for r in rows})}  ")
    # (#10) Raport szczegółowy to też raport — jawny `sandbox_status` w nagłówku.
    for linia in sandbox_status_lines(meta):
        add(linia)
    add("")
    add("Legenda: ✅ poprawna · 🟡 częściowa (punktacja częściowa) · ❌ błędna. "
        "Dla każdego testu podano odpowiedź modelu i odpowiedź wzorcową.")
    add("")

    domains = []
    for row in rows:
        if row["domain"] not in domains:
            domains.append(row["domain"])
    if sort_by == "level":
        domains = sorted(domains)

    for domain in domains:
        add(f"## {domain}")
        add("")
        tests: list[str] = []
        for row in rows:
            if row["domain"] == domain and row["test"] not in tests:
                tests.append(row["test"])
        for test in tests:
            subset = [r for r in rows if r["test"] == test]
            # „tylko błędne” NIE może wciągać pominiętych i niewysłanych —
            # inaczej raport o błędach modelu zapycha się zadaniami, których
            # model nie widział (fałszywe zero).
            def _realnie_bledna(r: dict) -> bool:
                v = str(r.get("verdict") or "")
                return v.startswith("❌") or v.startswith("🟡")

            if only_wrong and not any(_realnie_bledna(r) for r in subset):
                continue
            title = next((r["title"] for r in subset if r["title"]), "")
            level = next((r["level"] for r in subset), "")
            add(f"### `{test}` — {title} (poziom: {level})")
            add("")
            add("| Model | Wynik | Odpowiedź modelu |")
            add("|---|---|---|")
            for row in subset:
                answer = _fmt_answer(row["answer"], max_answer_chars).replace("|", "\\|").replace("\n", "<br>")
                add(f"| **{row['model']}** | {row['verdict']} | {answer} |")
            add("")
            reference = subset[0]["reference"] if subset else ""
            if reference:
                add("<details><summary>Poprawna odpowiedź (wzorzec)</summary>")
                add("")
                add("```")
                add(reference if len(reference) < 4000 else reference[:4000] + "\n… (obcięto)")
                add("```")
                add("")
                add("</details>")
                add("")
            detail = subset[0].get("detail")
            if detail:
                add(f"_Kryteria oceny: {detail[:300]}_")
                add("")

    add("## Tabela zbiorcza: test × model")
    add("")
    tests_all: list[str] = []
    for row in rows:
        if row["test"] not in tests_all:
            tests_all.append(row["test"])
    header = "| Test | " + " | ".join(models) + " |"
    add(header)
    add("|" + "---|" * (len(models) + 1))
    for test in tests_all:
        cells = []
        for model in models:
            match = next((r for r in rows if r["test"] == test and r["model"] == model), None)
            if match is None:
                cells.append("—")
            elif match["verdict"].startswith(("⏭️", "⚠️")):
                # POMINIĘTE i niewysłane nie są zerami — w tabeli zbiorczej
                # „0.00” wygląda identycznie jak realnie oblane zadanie.
                cells.append("—")
            else:
                cells.append(f"{match['score']:.2f}")
        add(f"| `{test}` | " + " | ".join(cells) + " |")
    add("")

    text = "\n".join(lines)
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    return path
