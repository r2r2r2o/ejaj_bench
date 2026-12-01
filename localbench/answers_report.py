"""Raport szczegolowy: dla kazdego modelu i kazdego testu - odpowiedz, poprawna odpowiedz, werdykt.

Dwa wyjscia:
  * Markdown (czytelny, z pelnymi odpowiedziami modeli)
  * CSV (do Excela / pandas - jedna linia = jeden test jednego modelu)
"""
from __future__ import annotations

import csv
import io
import json
import os
import re
from typing import Any

from .result_reader import _liczba_sygnalow_sse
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
        if record.get("grade_status") == "grader_error":
            return "⚠️ błąd gradera (nie oceniano)"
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
                "score": (None if rec.get("grade_status") in ("unassessed_infrastructure", "grader_error")
                          else _liczba(rec.get("score"))),
                "verdict": _verdict(_liczba(rec.get("score")), rec),
                "answer": rec.get("answer", ""),
                "reference": _reference(task) if task else "",
                "detail": rec.get("detail", ""),
                "finish_reason": rec.get("finish_reason", ""),
                "tokens_out": rec.get("tokens_out"),
                "wall_s": rec.get("wall_s"),
                # v3: samoocena jest OSOBNA — nie zmienia `score` powyżej.
                "self_grade_pct": rec.get("self_grade_pct"),
                "self_grade_weighted_pct": rec.get("self_grade_cumulative_pct"),
                "self_grade_gate_ok": rec.get("self_grade_gate_ok"),
                "self_grade_context_cleared": rec.get("self_grade_context_cleared"),
                "self_grade_bias": rec.get("self_grade_bias"),
                "channel_a_consistency": rec.get("channel_a_consistency"),
                "channel_a_answer": rec.get("channel_a_answer", ""),
                # Diagnostyka obcinania nie uczestniczy w ocenie ani rankingu.
                "self_grade_cross_pct": rec.get("self_grade_cross_pct"),
                "self_grade_input_truncated": rec.get("self_grade_input_truncated"),
                "self_grade_raw_truncated": rec.get("self_grade_raw_truncated"),
                "channel_a_input_b_truncated": rec.get("channel_a_input_b_truncated"),
                "channel_a_answer_truncated": rec.get("channel_a_answer_truncated"),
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
                "self_grade_pct": None,
                "self_grade_weighted_pct": None,
                "self_grade_gate_ok": None,
                "self_grade_context_cleared": None,
                "self_grade_bias": None,
                "channel_a_consistency": None,
                "channel_a_answer": "",
            })
    return rows


# Znaki podejrzane dla formuł w różnych aplikacjach i lokalizacjach.
# Ochrona jest ograniczona: zachowanie zależy od importu i zapisu w arkuszu.
_CSV_FORMULA_PREFIX = ("=", "+", "-", "@", "＝", "＋", "－", "＠", "\t", "\r", "\ufeff")


def _bezpieczna_komorka(v):
    """Ogranicza ryzyko formuł w tekście CSV, NIE gwarantuje bezpieczeństwa.

    Treści mogą pochodzić z modelu. Apostrof przed podejrzanym tekstem jest
    częścią danych i może zostać usunięty przez arkusz po zapisie/ponownym
    otwarciu. Importery i lokalizacje różnią się; pełne bezpieczeństwo wymaga
    polityki i testów docelowego arkusza. Separator i cytowanie obsługuje
    csv.DictWriter, nie ta funkcja. Zwykłe liczby ASCII pozostają bez zmian.
    """
    if not isinstance(v, str):
        return v
    text = v.replace("\n", " ⏎ ")
    if text.lstrip(" ").startswith(_CSV_FORMULA_PREFIX):
        # Same liczby ASCII z plusem/minusem zachowują kompatybilność analityczną.
        # Unicode lookalikes nie są automatycznie uznawane za liczby bezpieczne.
        if re.fullmatch(r"[+-]?[0-9]+(?:[.,][0-9]+)?", text.strip(" ")):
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
                        "self_grade_pct", "self_grade_weighted_pct", "self_grade_gate_ok",
                        "self_grade_context_cleared", "self_grade_bias",
                        "channel_a_consistency", "channel_a_answer", "sandbox_status",
                        "self_grade_cross_pct", "self_grade_input_truncated", "self_grade_raw_truncated",
                        "channel_a_input_b_truncated", "channel_a_answer_truncated"],
            delimiter=";",
        )
        writer.writeheader()
        for row in rows:
            dane = {k: _bezpieczna_komorka(v) for k, v in row.items()}
            obciecia = row.get("self_grade_input_truncated")
            if isinstance(obciecia, dict):
                try:
                    dane["self_grade_input_truncated"] = json.dumps(obciecia, ensure_ascii=False)
                except (TypeError, ValueError, OverflowError):
                    # Uszkodzone/stare wejście nie może położyć całego eksportu.
                    dane["self_grade_input_truncated"] = _bezpieczna_komorka(str(obciecia))
            dane["sandbox_status"] = _bezpieczna_komorka(sbx)
            writer.writerow(dane)
    return path


def _liczba_podejrzanych_score(results: dict) -> int:
    """Sygnał ograniczony do quality bez truthy error; nie jest walidacją."""
    from .score_audit import audit_score_quality

    counts = audit_score_quality(results)["score"]["bez_sygnalu_bledu"]
    akceptowane = {"liczba_w_zakresie", "tekst_float_w_zakresie"}
    return sum(count for category, count in counts.items() if category not in akceptowane)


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
    podejrzane_score = _liczba_podejrzanych_score(results)
    if podejrzane_score:
        add(f"> **Uwaga:** podejrzany score lub jego brak wykryto w {podejrzane_score} zapisanych "
            "rekordach quality bez sygnału błędu według ograniczonej diagnostyki. Brak sygnału "
            "nie potwierdza poprawności. Sprawdź oryginał; w repozytorium dostępne jest "
            "tools/audyt_score_wynikow.py (nie jest częścią wheel). CSV nie zawiera "
            "tej uwagi, a score i werdykty nie zostały zmienione.")
    sygnaly_sse = _liczba_sygnalow_sse(results)
    if sygnaly_sse:
        add(f"> **Możliwy sygnał SSE:** {sygnaly_sse} zapisanych rekordów odpowiedzi B. "
            "Sygnał nie dowodzi przyczyny ani kompletności strumienia i nie zmienia score; "
            "sprawdź JSON, raport zbiorczy oraz logi serwera.")
        if only_wrong:
            add("> Filtr błędnych odpowiedzi może ukryć szczegóły rekordów z sygnałem, "
                "które zostały ocenione jako poprawne.")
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
                # v3: dane samooceny muszą być widoczne także w raporcie końcowym.
                sg = row.get("self_grade_pct")
                sgc = row.get("self_grade_weighted_pct")
                if sg is not None or sgc is not None:
                    sg_txt = f"{_liczba(sg):.1f}%" if sg is not None else "—"
                    sgc_txt = f"{_liczba(sgc):.1f}%" if sgc is not None else "—"
                    gate = ("OK" if row.get("self_grade_gate_ok") is True
                            else "bramka: nie" if row.get("self_grade_gate_ok") is False else "?")
                    # Kreski są wewnątrz komórki tabeli GFM, więc muszą być
                    # escapowane także wewnątrz HTML <sub>; inaczej ucinają tekst.
                    answer += (f"<br><sub>Samoocena: {sg_txt} \\| skumulowana wg poziomów: {sgc_txt} "
                               f"\\| {gate} \\| waga w rankingu 0.0</sub>")
                obciecia = []
                fields = row.get("self_grade_input_truncated")
                if isinstance(fields, dict):
                    obciecia.extend("samoocena: " + label for key, label in
                                   (("zadanie", "zadanie"), ("wlasna", "odpowiedź B"),
                                    ("wzorzec", "wzorzec"), ("kontrola", "kontrola"))
                                   if fields.get(key) is True)
                if row.get("self_grade_raw_truncated") is True:
                    obciecia.append("zapis surowej samooceny (parser widział całość)")
                if row.get("channel_a_input_b_truncated") is True:
                    obciecia.append("wejście B do kanału A")
                if row.get("channel_a_answer_truncated") is True:
                    obciecia.append("zapis odpowiedzi A")
                if obciecia:
                    answer += "<br><sub>Obcięto: " + ", ".join(obciecia) + "</sub>"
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
                cells.append(f"{match['score']:.2f}" if match['score'] is not None else "—")
        add(f"| `{test}` | " + " | ".join(cells) + " |")
    add("")

    text = "\n".join(lines)
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    return path
