"""Generowanie raportu: tabela w terminalu + raport Markdown."""
from __future__ import annotations

import json
import os
from typing import Any

from .config import REASONING_EFFORTS
from .util import human_ms, now_stamp
from .sandbox_stamp import sandbox_status_lines
from .pokrycie import (PROG_POKRYCIA, etykieta_stanu, para_ocenione_zaplanowane,
                       stan_pokrycia)


def _komorka_pokrycia(q: dict) -> str:
    """Komórka „Pokrycie”: procent, para ocenione/zaplanowane i jawny stan.

    Sam procent jest zaproszeniem do porównania, którego nie uzasadnia:
    `score_pct` liczy się tylko z zadań ocenionych, więc dwa zadania z ocenami
    1 i 0 dają 50%, a po oznaczeniu drugiego jako awarię infrastruktury — 100%
    z jednego. Mianownik musi stać obok liczby.
    """
    wartosc = q.get("coverage_pct")
    tekst = "—" if wartosc is None else f"{_fmt(wartosc, '.2f')}%"
    ocen, plan = para_ocenione_zaplanowane(q)
    if ocen is not None and plan is not None:
        tekst += f" {ocen}/{plan}"
    stan = etykieta_stanu(stan_pokrycia(q))
    return f"{tekst} · {stan}" if stan else tekst


def _komorka_swe(s: dict) -> str:
    """mini-SWE: wynik z repo ocenionych (wada #52), ale plan musi stać obok.

    `total` jest celowo mianownikiem WYNIKU, nie planu — repo, które padło z
    awarii infrastruktury, nie jest porażką modelu. Bez liczby zaplanowanych
    `100,00%` z dwóch repo znaczyłoby to samo co `100,00%` z pięciu, czyli
    pełne zwycięstwo na jednej piątej zadania.
    """
    if s.get("pct") is None or not (s.get("total") or 0):
        return "-"
    tekst = _fmt(s.get("pct")) + "%"
    solved, scored = s.get("solved"), s.get("total")

    def _cała(v) -> bool:
        return isinstance(v, int) and not isinstance(v, bool)

    if _cała(solved) and _cała(scored):
        tekst += f" {solved}/{scored}"
    plan = s.get("planned_repos")
    if _cała(plan) and plan > 0:
        if _cała(scored) and scored != plan:
            tekst += f" · plan {plan} · NIEPEŁNY"
    else:
        tekst += " · plan nieznany"
    return tekst


# B8: jedyne, jawne nazwy sekcji v3. Wstrzykiwanie jest STRUKTURALNE (add()
# w miejscu budowy raportu), nie przez wyszukiwanie fragmentu gotowego tekstu:
# zmiana dowolnego sasiedniego naglowka nie moze wyciac sekcji 1b.
V3_SEKCJA_1B = "### 1b. Samoocena jakości (osobna warstwa v3)"
V3_SEKCJA_SAMOOCENA = "#### Samoocena jakości (osobna warstwa v3)"
V3_SG_NOTE = ("`Samoocena` i `Sam.waż.` są warstwą OSOBNĄ: nie wchodzą do `Jakość`, a ich "
              "waga w rankingu wynosi 0.0. `Sam.waż.` = 100·Σ(samoocena·√LEVEL_WEIGHT)/Σ√LEVEL_WEIGHT. "
              "Bramka jest heurystyczna; self-bias to proxy, bez niezależnego cross-grade nie kalibrujemy.")


# --------------------------------------------------------------------- terminal
def _fmt(v: Any, spec: str = "", dash: str = "-") -> str:
    """Formatuje liczbe/tekst do raportu. `None` -> myslnik.

    `float(...)` takze dla TEKSTU z liczba: pliki wynikowe bywaja pisane recznie
    albo przez starsze wersje harnessu (`"pct": "45.5"`), a wtedy
    `format("45.5", ".2f")` rzuca `ValueError: Unknown format code 'f' for object
    of type 'str'` i **wywala caly raport**. `_fmt` jest uzywane w kazdej tabeli.
    """
    if v is None:
        return dash
    if isinstance(v, str):
        try:
            v = float(v.replace(",", "."))
        except ValueError:
            return v
    if isinstance(v, (int, float)):
        try:
            return format(v, spec or ".2f")
        except (ValueError, TypeError):
            return str(v)
    return str(v)


def _obiekt(v) -> dict:
    """Warstwa wyniku jako OBIEKT. Zły typ => pusty słownik, nie traceback.

    Wada #47: wszystkie miejsca w raporcie robiły `_obiekt(m.get("quality")).get(...)`.
    Warunek `or {}` broni tylko przed `None` — a plik wynikowy z `"quality": "to nie
    obiekt"` (ręczny zapis, uszkodzony merge) dawał
    `AttributeError: 'str' object has no attribute 'get'` i wywalał CAŁY raport,
    mimo że `_fmt`/`_liczba` w tym samym pliku obsługują złe typy pól.
    """
    return v if isinstance(v, dict) else {}


def _liczba_metryki(v) -> float | None:
    """Dodatnia liczba z pola metryki (`12.5`, ``\"12,5\"``, None) albo None.

    Pliki wyników bywają pisane ręcznie i mają liczby jako tekst; tekst
    nieliczbowy, zero, NaN i nieskończoność nie są pomiarem.
    """
    if v is None or isinstance(v, bool):
        return None
    try:
        x = float(str(v).strip().replace(",", "."))
    except (TypeError, ValueError):
        return None
    return x if x > 0 and x == x and x != float("inf") else None


def _srednia_pol(rekordy, pole: str) -> float | None:
    """Średnia dodatnich wartości `pole` w rekordach zadań (bez błędów)."""
    if not isinstance(rekordy, list):
        return None
    wartosci = []
    for r in rekordy:
        if not isinstance(r, dict) or r.get("error"):
            continue
        v = _liczba_metryki(r.get(pole))
        if v is not None:
            wartosci.append(v)
    return sum(wartosci) / len(wartosci) if wartosci else None


def _metryki_z_jakosci(q: dict) -> tuple[dict, bool]:
    """Odtwarza decode / prefill / TTFT z warstwy jakości.

    Zwraca `(metryki, prefill_szacowany)`. Kolejność źródeł:

    1. `avg_*` z `summarize()` — przebiegi po P4 mają też `avg_prefill_tps`,
    2. średnia po rekordach `q["tasks"]` — starsze pliki wyników,
    3. prefill = `tokens_in / ttft_s` per zadanie, gdy jakość nie zapisała go
       wcale. To ten sam szacunek, którego `client.py` używa przy braku
       natywnych `timings` serwera — dlatego raport oznacza go jako „≈”.

    To NIE są mediany z powtórzeń warstwy `speed`: inne prompty, inne
    warunki. Wartości są jawnie oznaczone, żeby nie mieszać metod pomiaru.
    """
    rekordy = q.get("tasks")
    decode = _liczba_metryki(q.get("avg_decode_tps")) or _srednia_pol(rekordy, "decode_tps")
    ttft = _liczba_metryki(q.get("avg_ttft_s")) or _srednia_pol(rekordy, "ttft_s")
    prefill = (_liczba_metryki(q.get("avg_prefill_tps"))
               or _srednia_pol(rekordy, "prefill_tps"))
    szacowany = False
    if prefill is None and isinstance(rekordy, list):
        est = []
        for r in rekordy:
            if not isinstance(r, dict) or r.get("error"):
                continue
            ti = _liczba_metryki(r.get("tokens_in"))
            tf = _liczba_metryki(r.get("ttft_s"))
            if ti and tf:
                est.append(ti / tf)
        if est:
            prefill = sum(est) / len(est)
            szacowany = True
    return {"decode_tps": decode, "prefill_tps": prefill, "ttft_s": ttft}, szacowany


def _table(headers: list[str], rows: list[list[str]], align: str = "l") -> str:
    widths = [len(h) for h in headers]
    for row in rows:
        for i, cell in enumerate(row):
            widths[i] = max(widths[i], len(cell))
    sep = "  "
    lines = [sep.join(h.ljust(widths[i]) for i, h in enumerate(headers))]
    lines.append(sep.join("-" * widths[i] for i in range(len(headers))))
    for row in rows:
        lines.append(sep.join(cell.ljust(widths[i]) for i, cell in enumerate(row)))
    return "\n".join(lines)


def _liczba_samoocen(q: dict) -> str:
    """Deklaracja z zapisu, bez odtwarzania jej ze starych liczników."""
    value = q.get("self_grade_numeric_count")
    if type(value) is not int or value < 0:
        return "—"
    try:
        return str(value)
    except ValueError:  # nadmiernie duży int przekracza limit konwersji
        return "—"


def _jakosc_komorka(q: dict) -> str:
    """Kolumna „Jakość” w podsumowaniu konsoli — z jawnym powodem, gdy jej nie ma.

    Trzy różne sytuacje, które wcześniej wyglądały tak samo („-”):
      * `max == 0` i są pominięcia infrastruktury -> `n/d (1786 pominięte)`,
      * `max == 0` z błędami modelu -> `n/d (N bez odpowiedzi)`,
      * brak danych o jakości -> `-`.
    `pct` przy `max == 0` jest mylący: 0,00% znaczy „zmierzono zero punktów”,
    a tu nie zmierzono NIC.
    """
    def _l(v) -> int:
        try:
            return int(v or 0)
        except (TypeError, ValueError):
            return 0

    if (q.get("max") or 0) > 0 and q.get("pct") is not None:
        return _fmt(q.get("pct")) + "%"
    pominiete = _l(q.get("infra_skips"))
    bledy_gradera = _l(q.get("grader_errors"))
    bez_odp = _l(q.get("model_errors")) or _l(q.get("errors_count"))
    if pominiete:
        return f"n/d ({pominiete} pominięte)"
    if bledy_gradera:
        return f"n/d ({bledy_gradera} błędy gradera)"
    if bez_odp:
        return f"n/d ({bez_odp} bez odpowiedzi)"
    return "-"


def console_summary(results: dict) -> str:
    rows = []
    models = results.get("models", [])
    # Ranking sortuje po `pct`, ale `pct` liczy się TYLKO z zadań ocenionych.
    # Model, którego przebieg przerwał się po 4 zadaniach (wszystkie trafione),
    # miał 100% i wygrywał z modelem ocenionym na 1452 zadaniach. Dlatego model
    # z niepełnym pokryciem (< 90%) spada na koniec — nie jest porównywalny.
    def _liczba(v, domyslna: float = -1.0) -> float:
        """Patrz `_liczba` w `write_markdown` — ten sam problem w tabeli konsoli."""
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

    def _sg(q: dict, key: str) -> str:
        v = q.get(key)
        return _fmt(v) + "%" if v is not None else "—"

    def _klucz(m: dict) -> tuple:
        q = _obiekt(m.get("quality"))
        pokrycie = q.get("coverage_pct")
        niepelny = pokrycie is not None and _liczba(pokrycie, 100.0) < PROG_POKRYCIA
        return (1 if niepelny else 0, -_liczba(q.get("pct")), -_liczba(_obiekt(m.get("swe")).get("pct")))

    ranked = sorted(models, key=_klucz)
    uzyto_jakosci = False
    uzyto_estymaty = False
    for i, m in enumerate(ranked, 1):
        q = _obiekt(m.get("quality"))
        s = _obiekt(m.get("swe"))
        sp = dict(_obiekt(m.get("speed")).get("summary") or {})
        # `--layers quality` nie uruchamia warstwy `speed`, więc trzy kolumny
        # wydajności dostawały „-”, mimo że jakość mierzy te same wielkości
        # per zadanie (P4: także prefill). Uzupełniamy tylko BRAKUJĄCE
        # komórki i oznaczamy je „≈”, żeby nie udawać mediany z powtórzeń.
        alt: dict = {}
        if any(_liczba_metryki(sp.get(k)) is None
               for k in ("decode_tps", "prefill_tps", "ttft_s")):
            alt, szacowany = _metryki_z_jakosci(q)
            uzyto_estymaty = uzyto_estymaty or szacowany

        def _predkosc(klucz: str, spec: str, mnoznik: float = 1.0,
                      sufiks: str = "") -> str:
            nonlocal uzyto_jakosci
            v = _liczba_metryki(sp.get(klucz))
            if v is not None:
                return _fmt(v * mnoznik, spec) + sufiks
            a = alt.get(klucz)
            if a is not None:
                uzyto_jakosci = True
                return "≈" + _fmt(a * mnoznik, spec) + sufiks
            return "-"

        errors = m.get("errors") or []
        rows.append(
            [
                str(i),
                m.get("name") or "?",
                # Wada #66: `pct` liczy się tylko z ocenionych zadań, a `max == 0`
                # znaczy „NIE OCENIONO NIC” — nie „0%”. W przebiegu z Windows
                # (1786 zadań pominiętych przez PermissionError) kolumna pokazywała
                # „-”, a Status tylko pierwszy błąd, więc wyglądało to jak brak
                # danych o modelu, a nie jak awaria środowiska na całej skali.
                _jakosc_komorka(q),
                # „0.00%” przy ZERO ocenionych repozytoriów to nie wynik modelu
                # (wada #52) — wtedy uczciwie „-”.
                _komorka_swe(s),
                _predkosc("decode_tps", ".1f"),
                _predkosc("prefill_tps", ".0f"),
                _predkosc("ttft_s", ".0f", 1000.0, " ms"),
                human_ms(_obiekt(m.get("timings")).get("total_s")) if _obiekt(m.get("timings")).get("total_s")
                else human_ms(q.get("total_wall_s")),
                ("BŁĄD: " + errors[0].splitlines()[0][:44]) if errors else "OK",
                _sg(q, "self_grade_pct"),
                _sg(q, "self_grade_weighted_pct"),
            ]
        )
    headers = ["#", "Model", "Jakość", "mini-SWE", "decode t/s", "prefill t/s", "TTFT", "Czas", "Status",
               "Samoocena", "Sam.waż."]
    tabela = _table(headers, rows) if rows else "(brak wyników)"
    # PUNKT 3 KONTRAKTU: w tabeli konsoli nie ma kolumny pokrycia, więc bez tego
    # dopisku model oceniony na 30 z 50 wygląda tak samo jak model 1489 z 1489.
    # Nazwa warstwy jest wprost: `Jakość` to warstwa jakości, bez speed i mini-SWE.
    def _opis_pokrycia(m: dict) -> str:
        q = _obiekt(m.get("quality"))
        ocen, plan = para_ocenione_zaplanowane(q)
        proc = q.get("coverage_pct")
        para = f"{ocen}/{plan}" if ocen is not None and plan is not None else "?"
        proc = _fmt(proc, ".2f") + "%" if proc is not None else "brak danych"
        return f"{para} ({proc}, {etykieta_stanu(stan_pokrycia(q)) or 'pelne'})"

    niepelne_konsola = [(i, m) for i, m in enumerate(ranked, 1)
                        if stan_pokrycia(_obiekt(m.get("quality"))) in ("niepelne", "nieznane")]
    if niepelne_konsola:
        tabela += ("\nNIEPEŁNE POKRYCIE — procent liczony jest z zadań ocenionych, więc "
                   "nie porównuj tych wierszy z wierszami pełnymi: "
                   + "; ".join(f"#{i} {m.get('name') or '?'} {_opis_pokrycia(m)}"
                               for i, m in niepelne_konsola) + ".")
    if uzyto_jakosci:
        tabela += ("\n≈ decode t/s, prefill t/s i TTFT uzupełnione z pomiarów warstwy jakości "
                   "(średnia po zadaniach) — to NIE mediana z powtórzeń warstwy speed.")
        if uzyto_estymaty:
            tabela += (" Prefill odtworzony jako tokeny wejściowe / TTFT — szacunek, "
                       "nie pomiar silnika.")
        tabela += " Pełne pomiary: --layers quality,speed."
    if any(_obiekt(m.get("quality")).get("self_grade_pct") is not None for m in models):
        tabela += ("\nSamoocena i Sam.waż. to OSOBNA warstwa v3: waga w rankingu jakości = 0.0; "
                   "Sam.waż. jest ważona sqrt(LEVEL_WEIGHT[level]).")
    if any(_obiekt(m.get("quality")).get("self_grade_pct") is not None
           or _obiekt(m.get("quality")).get("self_grade_weighted_pct") is not None for m in models):
        liczby = "; ".join(f"#{i}={_liczba_samoocen(_obiekt(m.get('quality')))}"
                          for i, m in enumerate(ranked, 1))
        tabela += ("\nLiczba wartości samooceny wg pozycji w tabeli: " + liczby + ". "
                   "To deklaracja filtra średniej; — oznacza brak poprawnej deklaracji, nie zero. "
                   "Filtr nie wyklucza self_grade_error; liczba nie dowodzi wykonania, "
                   "kalibracji ani izolacji.")
    return tabela


# --------------------------------------------------------------------- markdown
def _md_table(headers: list[str], rows: list[list[str]]) -> str:
    out = ["| " + " | ".join(headers) + " |", "|" + "|".join(["---"] * len(headers)) + "|"]
    for row in rows:
        out.append("| " + " | ".join(cell.replace("|", "\\|") for cell in row) + " |")
    return "\n".join(out)


def _bar(pct: float | None, width: int = 10) -> str:
    if pct is None:
        return "-"
    # `float(...)`: pliki wynikow maja czasem `"pct": "45.5"` (recznie pisane
    # albo starszy format). `min(100.0, "45.5")` rzucalo TypeError i kladlo raport.
    try:
        pct = float(str(pct).replace(",", "."))
    except (TypeError, ValueError):
        return "-"
    filled = int(round(width * max(0.0, min(100.0, pct)) / 100.0))
    return "█" * filled + "·" * (width - filled) + f" {pct:.2f}%"


def winner(models: list[dict], key: str, sub: str = "pct") -> dict | None:
    """Wybór według deklarowanego wyniku, z preferencją pokrycia ≥90%.

    Gdy brak takiego kandydata, funkcja wybiera spośród wszystkich z wynikiem,
    także przy niskim lub nieznanym pokryciu. Próg nie dowodzi kompletności,
    wspólnych zadań ani porównywalności; wybór nie jest testem przewagi.
    """
    scored = [(m, _obiekt(m.get(key)).get(sub)) for m in models]
    scored = [(m, s) for m, s in scored if s is not None]
    if not scored:
        return None
    # BRAK DANYCH O POKRYCIU ≠ PEŁNE POKRYCIE. Wcześniej `or 100.0` wstawiało
    # 100 dla modeli bez pola `coverage_pct`, więc wybór „najlepszego modelu"
    # (`winner`) mógł wskazać przebieg, o którym nic nie wiadomo o pokryciu,
    # ponad przebiegiem oznaczonym jako niepełny (np. 40%).
    # Zostawiamy tylko te, o których WIEMY, że są pełne; jeśli takich nie ma,
    # schodzimy do wszystkich ocenionych.
    def _pokrycie_znane(m: dict) -> float:
        # Tekst nie może wywrócić raportu: `coverage_pct: "abc"` (ręczny plik)
        # rzucał `ValueError: could not convert string to float` w środku
        # wyboru „najlepszego modelu” — czyli cały raport padał na polu,
        # które miało tylko POMAGAĆ w rankingu (wada #47).
        wartosc = _obiekt(m.get("quality")).get("coverage_pct")
        if wartosc is None:
            return -1.0
        try:
            return float(str(wartosc).strip().replace(",", "."))
        except (TypeError, ValueError):
            return -1.0

    pelne = [(m, s) for m, s in scored if _pokrycie_znane(m) >= PROG_POKRYCIA]
    return max(pelne or scored, key=lambda t: t[1])[0]


def _tryb_przebiegu(modes: list[dict]) -> str:
    """Jednozdaniowy opis trybu: sekwencyjnie czy równolegle, z iloma zadaniami.

    `concurrency` w pliku jest `None` dla przebiegów sprzed wprowadzenia pola
    (czyli sekwencyjnych) — dlatego `None` czytamy jako 1, a nie „nieznane”.
    """
    # `None` NIE jest „brakiem danych” — to przebieg sprzed pola, czyli 1.
    # Wcześniejsza wersja robiła `discard(None)` PRZED sprawdzeniem różnic,
    # więc [None, 2] wyglądało jak „tylko 2” i gubiło ostrzeżenie o różnych
    # trybach (złapane testem `test_raport_pokazuje_tryb_przebiegu`).
    surowe = [_obiekt(m.get("quality")).get("concurrency") for m in modes if m.get("quality")]
    if not surowe:
        return "sekwencyjnie (1 zadanie naraz)"
    liczby = sorted({int(w) if w else 1 for w in surowe})
    if len(liczby) > 1:
        return f"**różny między modelami**: {liczby} — tok/s nieporównywalne; przy --jobs >1 brak potwierdzonego erase KV"
    n = liczby[0]
    if n <= 1:
        return "sekwencyjnie (1 zadanie naraz)"
    return (f"równolegle, `--jobs {n}` — tok/s i TTFT to przepustowość, nie czas "
            f"jednego zapytania; globalne erase KV pominięte, izolacja server-side niepotwierdzona")


def render_markdown(results: dict, *, comparison_pair: tuple[str, str] | None = None,
                    comparison_precomputed: dict | None = None) -> str:
    """Zbuduj tekst bez tworzenia plików; nie waliduje całego schematu danych."""
    meta = results.get("meta", {})
    models = results.get("models", [])
    # `meta.host` / `meta.settings` to OBIEKTY w pliku z tego harnessu, ale pliki
    # wyników bywają pisane ręcznie i scalane (`merge`). Wtedy trafia się tekst:
    # `host: "maszyna-A"` dawało `AttributeError: 'str' object has no attribute 'get'`
    # w `host.get('cpu_model')` — surowy traceback przy `merge` I przy `report`.
    # Zła wartość nie może wywalić raportu: pokazujemy ją, ale nie indeksujemy.
    host = meta.get("host", {})
    if not isinstance(host, dict):
        host = {"platform": str(host)[:80]} if host else {}
    settings = meta.get("settings", {})
    if not isinstance(settings, dict):
        settings = {}
    cats: list[str] = []
    for m in models:
        for cat in (_obiekt(m.get("quality")).get("by_category") or {}):
            if cat not in cats:
                cats.append(cat)
    domain_order = ["wiedza", "rozumowanie", "matematyka", "logika", "instrukcje", "kod", "debug",
                    "dane", "programowanie", "csharp", "polski", "angielski"]
    cats = [d for d in domain_order if d in cats] + [d for d in cats if d not in domain_order]

    lines: list[str] = []
    add = lines.append

    add("# Benchmark lokalnych modeli LLM (llama.cpp / CPU)")
    add("")
    add(f"**Data pomiaru:** {meta.get('started', '?')} → {meta.get('finished', '?')}  ")
    layers = meta.get("layers", [])
    layers_text = (", ".join(layers) if isinstance(layers, list) and all(isinstance(x, str) for x in layers)
                   else "nieznane (niepoprawny format w danych)")
    add(f"**Warstwy:** {layers_text}  ")
    add(f"**Harness:** localbench {meta.get('version', '')}  ")
    # WERSJA ZESTAWU PYTAŃ w raporcie, nie tylko w JSON (B.2k).
    # Bez tego dwa raporty markdown wyglądają identycznie, choć mogą być
    # policzone na różnej liczbie pytań — a to zmienia wniosek (zmierzone:
    # 0,8 vs 4,7 pkt proc. na tych samych dwóch modelach).
    if meta.get("tasks_set_label"):
        add(f"**Katalog pytań (pochodzenie):** `{meta['tasks_set_label']}` — {meta.get('tasks_count', '?')} zadań "
            f"(treść `{str(meta.get('tasks_content_hash', ''))[:12]}`, "
            f"ocena `{str(meta.get('tasks_rubric_hash', ''))[:12]}`)  ")
    elif meta.get("tasks_version_error"):
        add(f"**Katalog pytań (pochodzenie):** wersja niedostępna ({meta['tasks_version_error']})  ")
    else:
        add("**Katalog pytań (pochodzenie):** ⚠️ brak wersji — wynik ze starszego formatu, "
            "nie porównuj go z nowszymi bez zawężenia do wspólnych zadań  ")
    # pkt 2: odrębnie liczebność i identyczność ZESTAWU UŻYTEGO w planie.
    # Powyżej jest katalog, z którego zadania POCHODZĄ — raport pokazywał
    # 1786 także dla kilkunastozadaniowego planu rdzenia. To prawdziwe
    # zdanie, ale nie o tym, na czym liczby policzono.
    plany = []
    for m in (results.get("models") or []):
        q = m.get("quality") if isinstance(m, dict) else None
        ref = q.get("run_spec_ref") if isinstance(q, dict) else None
        if isinstance(ref, dict) and ref.get("plan_set_label"):
            plany.append((str(ref["plan_set_label"]),
                          ref.get("planned_count") if isinstance(ref.get("planned_count"), int) else None))
    if plany:
        etykiety = sorted({etykieta for etykieta, _ in plany})
        liczebnosci = sorted({liczba for _, liczba in plany if liczba is not None})
        if len(etykiety) == 1:
            ile = str(liczebnosci[0]) if len(liczebnosci) == 1 else "?"
            add(f"**Zestaw w planie:** `{etykiety[0]}` — {ile} zadań policzonych "
                f"z katalogu powyżej  ")
        else:
            add(f"**Zestaw w planie:** ⚠️ {len(etykiety)} wariantów "
                f"({', '.join(etykiety[:3])}{'…' if len(etykiety) > 3 else ''}) — "
                "tablica zestawia liczby z różnych zestawów zadań  ")
    else:
        # Żaden wpis nie ma tożsamości zestawu (schema_version 2 albo plik bez
        # RunSpecu). Liczebność planu i tak trzeba pokazać: bez tego nagłówek
        # mówi wyłącznie o katalogu, a liczby w tabeli policzono na węższym
        # zbiorze. Nazwy po imieniu — nie udajemy, że mamy `plan_set_hash`.
        liczebnosci = []
        for m in (results.get("models") or []):
            q = m.get("quality") if isinstance(m, dict) else None
            if not isinstance(q, dict):
                continue
            plan_klucze = q.get("planned_keys")
            ile = (len(plan_klucze) if isinstance(plan_klucze, list)
                   else q.get("expected_tasks") if isinstance(q.get("expected_tasks"), int)
                   else None)
            if ile:
                liczebnosci.append(ile)
        if liczebnosci:
            ile = (str(liczebnosci[0]) if len(set(liczebnosci)) == 1
                   else "różna liczba")
            add(f"**Zestaw w planie:** ⚠️ {ile} zadań policzonych z katalogu powyżej, "
                "ale bez tożsamości zestawu (dokument bez `plan_set_hash`) — "
                "porównuj po `run_spec_id`, nie po nazwie katalogu  ")
    # (#10) Jawny `sandbox_status` w KAŻDYM raporcie Markdown. Funkcja czyta
    # tylko `meta` — nigdy nie odpala sondy izolacji przy renderowaniu cudzego
    # pliku, więc brak statusu (starszy format) jest pokazany uczciwie.
    for linia in sandbox_status_lines(meta):
        add(linia)
    if meta.get("settings_note"):
        add(f"**⚠️ Różne warunki:** {meta['settings_note']}  ")
    # (#89) Jawna zgoda na `merge --allow-legacy/--allow-mixed` musi być
    # widoczna TAKŻE w Markdownie — inaczej raport udaje jednolity pomiar.
    mi = _obiekt(meta.get("merge_identity"))
    if mi.get("status") in ("legacy", "mixed", "unverified"):
        wyjatki = mi.get("wyjatki") or []
        add(f"**⚠️ Tożsamość przebiegów:** `{mi['status']}` — to zestawienie "
            f"historycznych/różnych pomiarów, NIE jeden zweryfikowany przebieg"
            + (f" ({len(wyjatki)} jawne wyjątki)" if wyjatki else "") + "  ")
    if meta.get("tasks_drift"):
        zrodla = ", ".join(f"`{k}`" for k in meta["tasks_drift"])
        add(f"**⚠️ Rozjazd zestawu:** scalony wynik zawiera zadania z innego wydania "
            f"({zrodla}) — pokrycie i wynik mogą być nieporównywalne  ")
    if host:
        add(f"**Sprzęt / system:** {host.get('cpu_model') or '?'} | rdzenie: {host.get('cpu_count', '?')} | "
            f"RAM: {host.get('ram_gb') or '?'} GB | {host.get('platform', '')}")
        # Przy „?” trzeba powiedziec, KTORY poziom odczytu zawiodl — inaczej
        # nie da sie tego zdiagnozowac z samego raportu (patrz B.2b w code review).
        braki = [f"{co}: {metoda}" for co, metoda in _obiekt(host.get("methods")).items()
                 if metoda.startswith("brak")]
        if braki:
            add("")
            add("> **Nie udało się odczytać danych sprzętowych** — " + "; ".join(braki) +
                ". Podaj CPU/RAM ręcznie, jeśli wynik ma być porównywalny.")
    # TRYB PRZEBIEGU — bez tego nie widać, że dwa pliki mierzono w RÓŻNYCH
    # warunkach. Zmierzone: `045256` szedł sekwencyjnie (concurrency None),
    # a `123120` z `--jobs 2`; porównywanie ich bez tej informacji jest
    # nieuprawnione (patrz B.2o w code review).
    tryb = _tryb_przebiegu(models)
    if tryb:
        add("")
        add(f"**Tryb przebiegu:** {tryb}")
    add("")
    add("> Wyniki dotyczą **tej konkretnej maszyny, kwantyzacji i konfiguracji serwera**. "
        "Liczby tok/s nie są uniwersalne; nawet temperature 0 i stały seed nie gwarantują powtarzalności. "
        "Ustawienia tego raportu podano w metodyce, jeśli są dostępne.")
    add("")

    # ------------------------------------------------------------ tabela główna
    add("## 1. Tabela zbiorcza")
    add("")
    rows = []
    def _liczba(v, domyslna: float = -1.0) -> float:
        """Wartosc liczbowa z dowolnego zapisu (`45.5`, `"45.5"`, `"45,5"`).

        `coverage_pct: "100.0"` (tekst) wywalalo `TypeError: '<' not supported
        between instances of 'str' and 'float'` juz przy sortowaniu rankingu,
        a `score: "1.0"` — `ValueError: Unknown format code 'f'` w tabeli.
        Jeden zly rekord kladl CALY raport wszystkich modeli.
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

    def _klucz_md(m: dict) -> tuple:
        q = _obiekt(m.get("quality"))
        pokrycie = q.get("coverage_pct")
        niepelny = pokrycie is not None and _liczba(pokrycie, 100.0) < PROG_POKRYCIA
        return (1 if niepelny else 0, -_liczba(q.get("pct")), -_liczba(_obiekt(m.get("swe")).get("pct")))

    def _sg_md(q: dict, key: str) -> str:
        v = q.get(key)
        return _fmt(v) + "%" if v is not None else "—"

    def _ma_samoocene(models_: list[dict]) -> bool:
        return any(_obiekt(m.get("quality")).get("self_grade_pct") is not None
                   or _obiekt(m.get("quality")).get("self_grade_weighted_pct") is not None
                   for m in models_)

    def _wiersze_samooceny(models_: list[dict]) -> list[str]:
        """B8: jedna definicja tabeli 1b dla obu miejsc raportu."""
        wiersze = [
            "| Model | Średnia samoocena | Liczba wartości | Skumulowana wg skali trudności | Bramka OK | KV cleared | Waga w rankingu |",
            "|---|---:|---:|---:|---:|---:|---:|",
        ]
        for m in models_:
            q = _obiekt(m.get("quality"))
            gate = q.get("self_grade_gate_ok_pct")
            kv = q.get("self_grade_context_cleared_pct")
            wiersze.append(
                f"| **{m.get('name') or '?'}** | {_sg_md(q, 'self_grade_pct')} | "
                f"{_liczba_samoocen(q)} | {_sg_md(q, 'self_grade_weighted_pct')} | "
                f"{_fmt(gate) + '%' if gate is not None else '—'} | "
                f"{_fmt(kv) + '%' if kv is not None else '—'} | 0.0 |")
        wiersze.append("")
        wiersze.append(
            "_W obecnym podsumowaniu bramka i KV liczą wyłącznie flagi `true` jako "
            "pozytywne deklaracje; w mianowniku są wszystkie odpowiedzi, również te "
            "z brakującymi lub niepoprawnymi flagami. Brak deklaracji nie dowodzi "
            "faktycznego niepowodzenia, a deklaracja nie jest niezależnym audytem. "
            "Gotowe liczby mogą pochodzić ze starszych wersji lub innych źródeł._")
        wiersze.append("")
        wiersze.append(
            "_Liczba wartości to deklarowany licznik wartości samooceny przyjętych przez "
            "filtr średniej w bieżącym podsumowaniu; `—` oznacza brak wiarygodnej "
            "deklaracji licznika, nie zero. Licznik nie sprawdza `self_grade_error`, "
            "nie dowodzi udanej samooceny ani kalibracji i nie jest niezależnym audytem. "
            "Starszy lub zmieniony plik może zawierać niespójne pola._")
        wiersze.append("")
        return wiersze

    ranked = sorted(models, key=_klucz_md)
    uzyto_jakosci_md = False
    uzyto_estymaty_md = False
    for i, m in enumerate(ranked, 1):
        q = _obiekt(m.get("quality"))
        s = _obiekt(m.get("swe"))
        sp = dict(_obiekt(m.get("speed")).get("summary") or {})
        # P4: `--layers quality` nie ma obiektu `speed`. Uzupełniamy tylko
        # BRAKUJĄCE metryki z pomiarów jakości (także prefill, który od teraz
        # jest zapisywany w rekordach; dla starych plików: tokens_in / TTFT).
        # Znacznik `*` idzie na konkretną komórkę, nie na cały wiersz.
        z_j: set[str] = set()
        if any(_liczba_metryki(sp.get(k)) is None
               for k in ("decode_tps", "prefill_tps", "ttft_s")):
            alt, szacowany = _metryki_z_jakosci(q)
            for k in ("decode_tps", "prefill_tps", "ttft_s"):
                if _liczba_metryki(sp.get(k)) is None and alt.get(k) is not None:
                    sp[k] = alt[k]
                    z_j.add(k)
            if szacowany and "prefill_tps" in z_j:
                uzyto_estymaty_md = True
        uzyto_jakosci_md = uzyto_jakosci_md or bool(z_j)
        rows.append(
            [
                str(i),
                f"**{m.get('name') or '?'}**",
                _fmt(q.get("pct")) + "%" if q.get("pct") is not None else "-",
                # „0.00%” przy ZERO ocenionych repozytoriów to nie wynik modelu
                # (wada #52) — wtedy uczciwie „-”.
                _komorka_swe(s),
                (_fmt(sp.get("decode_tps"), ".1f") + ("*" if "decode_tps" in z_j else ""))
                if sp.get("decode_tps") else "-",
                (_fmt(sp.get("prefill_tps"), ".0f") + ("*" if "prefill_tps" in z_j else ""))
                if sp.get("prefill_tps") else "—",
                (human_ms(sp.get("ttft_s")) + ("*" if "ttft_s" in z_j else ""))
                if sp.get("ttft_s") else "-",
                human_ms(_obiekt(m.get("timings")).get("total_s")) if _obiekt(m.get("timings")).get("total_s")
                else human_ms(q.get("total_wall_s")),
                f"{m['load_s']:.1f} s" if m.get("load_s") else "-",
                ("❌ " + (m.get("errors") or [""])[0].splitlines()[0][:90]) if m.get("errors") else "✅",
                _fmt(q.get("coding_pct")) + "%" if q.get("coding_pct") is not None and q.get("coding_tasks") else "— (brak zadań)",
                _fmt(q.get("language_pct")) + "%" if q.get("language_pct") is not None and q.get("language_tasks") else "— (brak zadań)",
                # POKRYCIE: bez tej kolumny `pct` wygląda na porównywalny, choć
                # bywa policzony z garstki zadań po przerwaniu przebiegu.
                # POKRYCIE: `None` to BRAK DANYCH, nie „wszystko pokryte".
                # Wcześniej warunek `is not None and < 100` wstawiał sztywne
                # „100.00%" także wtedy, gdy pole nie istniało — model, którego
                # zadania oceniono na 33%, wyglądał na w pełni pokryty.
                _komorka_pokrycia(q),
                _sg_md(q, "self_grade_pct"),
                _sg_md(q, "self_grade_weighted_pct"),
            ]
        )
    add(_md_table(
        ["#", "Model", "Jakość", "mini-SWE", "decode tok/s", "prefill tok/s", "TTFT", "Czas całkowity",
         "Start serwera", "Status", "Kod+debug+C#", "PL+EN", "Pokrycie (ocen./plan.)",
         "Samoocena", "Sam.waż."],
        rows,
    ))
    add("")
    if uzyto_jakosci_md:
        add("`*` decode / prefill tok/s i TTFT uzupełnione z pomiarów warstwy jakości "
            "(średnia po zadaniach) — warstwa wydajności nie była uruchamiana lub nie "
            "podała danej metryki. To nie są mediany z powtórzeń `--layers speed`.")
        if uzyto_estymaty_md:
            add("Prefill w starszych plikach odtworzono jako `tokens_in / TTFT` — szacunek, "
                "nie pomiar silnika.")
        add("")

    # v3: raport porównawczy pod cel nadrzędny (Δ + CI + MDE, bez kalibracji).
    from .v3.reporter import comparison_markdown
    _cmp = comparison_markdown(results, pair=comparison_pair, precomputed=comparison_precomputed)
    if _cmp:
        add(_cmp)

    if _ma_samoocene(models):
        add(V3_SEKCJA_1B)
        add("")
        for _wiersz in _wiersze_samooceny(models):
            add(_wiersz)
        add(V3_SG_NOTE)
        add("")
        from .v3.calibration_report import calibration_diagnostics_markdown
        _diag = calibration_diagnostics_markdown(results)
        if _diag:
            add(_diag)

    # ---------------------------------------------------------------- werdykt
    # Przerwane zadania MUSZĄ być widoczne w werdykcie, nie dopiero w sekcji 4:
    # czytelnik widzi N rekordów przy M zadaniach i musi wiedzieć, że to nie zera.
    for m in models:
        q = _obiekt(m.get("quality"))
        przerwane = q.get("aborted_tasks") or 0
        if przerwane:
            klucze = ", ".join(f"`{k}`" for k in (q.get("aborted_keys") or [])[:5])
            if _obiekt(q.get("coverage_policy")).get("version") == "declared-plan-v1":
                # Po resume pola mogą opisywać przebieg bazowy, a łatka mogła
                # już uzupełnić te klucze. Nie oznaczaj ich obecnie jako braków.
                add(f"> **Historyczne pola przerwania:** `{m.get('name') or '?'}` — "
                    f"zapisano licznik **{przerwane}**; przykładowe klucze: {klucze or 'brak'}. "
                    "Pola mogą pochodzić z wcześniejszego wejścia i nie ustalają liczby niewysłanych zadań po scaleniu.")
                add("")
                continue
            reszta = przerwane - len(q.get("aborted_keys") or [])
            if reszta > 0:
                klucze += f" i {reszta} więcej"
            add(f"> **Przerwano przed wysłaniem:** `{m.get('name') or '?'}` — **{przerwane}** zadań "
                f"nie dotarło do modelu (przebieg zatrzymany po serii błędów serwera). "
                f"Nie mają oceny, bo nie było czego oceniać — **nie są to zera**. "
                f"Pierwsze: {klucze}. Procent liczony jest z zadań ocenionych; "
                f"porównywalność nie wynika z samego tego procentu i wymaga sprawdzenia "
                f"wspólnych zadań, braków oraz warunków przebiegu.")
            add("")

    for m in models:
        tasks = _obiekt(m.get("quality")).get("tasks")
        flagged = [r for r in tasks if isinstance(r, dict) and r.get("channel_b_sse_error_event") is True] if isinstance(tasks, list) else []
        if flagged:
            keys = ", ".join(f"`{str(r.get('key') or '?')}`" for r in flagged[:5])
            add(f"> **Możliwy sygnał SSE:** `{m.get('name') or '?'}` — "
                f"{len(flagged)} zapisanych odpowiedzi B z polem `error` różnym od null w obiekcie SSE "
                f"(pierwsze: {keys}). Deklaracja nie dowodzi przyczyny ani pełności strumienia; "
                "nie zmienia score. Sprawdź logi przed porównaniem.")
            add("")
    add("## 2. Werdykt")
    add("")
    bullets: list[str] = []
    wq = winner(models, "quality")
    if wq:
        # `score`/`max` to teraz sumy WAŻONE — dzielenie daje ten sam procent co `pct`.
        # Wcześniej stały tu sumy bez wag, więc wiersz pokazywał dwa różne wyniki
        # (np. 326/1076 = 30,3% obok 27,9%).
        qk = _obiekt(wq.get("quality"))
        # PUNKT 3 KONTRAKTU: przy wyniku musi stać, ile było ocenionych i ile
        # zaplanowanych. Procent liczony z ocenionych bywa prawdziwy i jednocześnie
        # nieporównywalny — bez pary nie da się tego rozpoznać.
        ocen_k, plan_k = para_ocenione_zaplanowane(qk)
        para = (f", ocenionych {ocen_k}/{plan_k}"
                if ocen_k is not None and plan_k is not None else "")
        adnotacja = {
            "niepelne": " — wynik NIEPEŁNY (pokrycie pod progiem), nieporównywalny z pełnym",
            "nieznane": " — pokrycie NIEZNANE (brak deklaracji planu), procent z samych zapisanych odpowiedzi",
        }.get(stan_pokrycia(qk), "")
        bullets.append(f"- **Wskazanie opisowe jakości ogólnej:** `{wq['name']}` — {_fmt(qk.get('pct'))}% "
                       f"({_fmt(qk.get('score'))}/{_fmt(qk.get('max'))} pkt ważonych{para})"
                       " — wybór według dostępnych deklaracji, nie dowód porównywalności ani przewagi; "
                       "przy braku kandydata z pokryciem ≥90% obejmuje również wyniki częściowe lub o nieznanym pokryciu."
                       + adnotacja)

    ws = None
    # Wada #47: `max()` dostawał SUROWE wartości. W pliku wynikowym pole bywa
    # tekstem ("45.5", "45,5", "brak") — ręcznie pisany plik albo starszy format.
    # Wtedy tekst wygrywał z liczbą (porównanie leksykalne) albo rzucał
    # `TypeError: '>' not supported between 'float' and 'str'` i wywalał CAŁY raport
    # mimo tego, że `_liczba`/`_fmt` w tym samym pliku już to obsługują.
    def _jak_liczba(v) -> float | None:
        if v is None:
            return None
        if isinstance(v, str):
            try:
                v = float(v.strip().replace(",", "."))
            except ValueError:
                return None          # "brak"/"—" to nie wynik, a nie wyjątek
        try:
            return float(v)
        except (TypeError, ValueError):
            return None

    # Wada #52: `total == 0` to „nie oceniono żadnego repo” (pad serwera), a nie
    # wynik 0,00%. Taki model nie może zostać „najlepszy w mini-SWE”.
    scored = [(m, _jak_liczba(_obiekt(m.get("swe")).get("pct"))) for m in models
              if (_obiekt(m.get("swe")).get("total") or 0) > 0]
    scored = [(m, s) for m, s in scored if s is not None]
    if scored:
        ws = max(scored, key=lambda t: t[1])[0]
        swe_w = _obiekt(ws.get("swe"))
        # PUNKT 3 KONTRAKTU: przy wyniku mini-SWE musi być widać, ile repo było
        # zaplanowanych — `total` jest mianownikiem wyniku (bez awarii
        # infrastruktury), a nie planem.
        plan_swe = swe_w.get("planned_repos")
        para_swe = (f", zaplanowanych {plan_swe}"
                    if isinstance(plan_swe, int) and not isinstance(plan_swe, bool) else "")
        bullets.append(f"- **Najlepszy w mini-SWE (kod agentowy):** `{ws['name']}` — {_fmt(swe_w.get('pct'))}% "
                       f"({swe_w.get('solved')}/{swe_w.get('total')} repo{para_swe}, "
                       f"testy {_fmt(swe_w.get('tests_pct'))}%)"
                       + (f" — {len(_obiekt(ws.get('swe')).get('infra_error_repos') or [])} repo pominięte "
                          f"(błąd infrastruktury)"
                          if _obiekt(ws.get('swe')).get('infra_error_repos') else ""))

    def _liczba(v, domyslna: float | None = None) -> float | None:
        """Liczba z dowolnego zapisu (`150.5`, `"150.5"`, `"150,5"`), inaczej domyslna.

        Uzywana przy polach wydajnosci: `decode_tps: "150.5"` (plik pisany recznie
        albo przez starsza wersje) rzucal `ValueError: Unknown format code 'f'`
        w sekcji „Najszybszy (decode)” i kladl CALY raport.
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

    # Wada #62: `speed_models` filtrowało `if s` — przepuszczało wartość UJEMNĄ.
    # `decode_tps = -5` (błąd pomiaru, ręcznie wpisany plik) trafiał do
    # `(d / max_decode) ** 0.5`, gdzie dzielenie przez dodatnie max daje liczbę
    # ujemną, a `(-x) ** 0.5` w Pythonie to liczba ZESPOLONA — porównanie
    # `complex > float` rzuca `TypeError` i kładzie CAŁY raport (nie tylko sekcję).
    # Prędkość odczytu nie może być ujemna, więc taka wartość = brak pomiaru.
    speed_models = [(m, _liczba((_obiekt(m.get("speed")).get("summary") or {}).get("decode_tps")))
                    for m in models]
    speed_models = [(m, s) for m, s in speed_models if s is not None and s > 0]
    if speed_models:
        fastest = max(speed_models, key=lambda t: t[1])[0]
        bullets.append(f"- **Najszybszy (decode):** `{fastest['name']}` — "
                       f"{_fmt(_liczba(fastest['speed']['summary'].get('decode_tps')))} tok/s"
                       " — wybór z dostępnych liczb nie dowodzi porównywalności źródeł ani warunków.")

    # najlepszy kompromis: jakosc * szybkosc (znormalizowane)
    if speed_models and any(_obiekt(m.get("quality")).get("pct") is not None for m in models):
        max_decode = max(s for _, s in speed_models)
        best_bal = None
        for m in models:
            q = _liczba(_obiekt(m.get("quality")).get("pct"))
            d = _liczba((_obiekt(m.get("speed")).get("summary") or {}).get("decode_tps"))
            if q is None or not d:
                continue
            # `max_decode` może być 0, gdy wszystkie pomiary są zerowe — wtedy
            # iloraz jest nieokreślony, a nie „nieskończenie dobry”. Prędkość
            # MUSI być dodatnia: `not d` przepuszczało -5.0 (bo `not -5.0` to
            # False), a wtedy `(d/max)**0.5` dawało liczbę zespoloną.
            if d is None or d <= 0 or max_decode <= 0:
                continue
            bal = (q / 100.0) * (d / max_decode) ** 0.5
            if best_bal is None or bal > best_bal[1]:
                best_bal = (m, bal)
        if best_bal:
            bullets.append(f"- **Maksimum opisowe jakość×szybkość:** `{best_bal[0]['name']}` "
                           f"(jakość {_fmt(_obiekt(best_bal[0].get('quality')).get('pct'))}%, "
                           f"{_fmt((_obiekt(best_bal[0].get('speed')).get('summary') or {}).get('decode_tps'))} tok/s)"
                           " — wybór z dostępnych liczb nie dowodzi porównywalności źródeł ani warunków.")
    # V3 zakazuje ogłaszania zwycięzcy grupy bez CI: historyczne
    # coding_pct/language_pct to inne agregaty niż 9 grup i nie mają CI.
    # Nie interpretuj przełączenia środowiska jako wymazania protokołu danych.
    from .v3.config import v3_enabled as _v3_enabled
    def _v3_w_danych(model: dict) -> bool:
        q = _obiekt(model.get("quality"))
        if _obiekt(q.get("v3")).get("two_channel_enabled") is True:
            return True
        tasks = q.get("tasks")
        return isinstance(tasks, list) and any(
            isinstance(row, dict) and row.get("v3_enabled") is True for row in tasks)
    _dane_v3 = any(_v3_w_danych(m) for m in models)
    if _v3_enabled() or _dane_v3:
        if any(_obiekt(m.get("quality")).get("coding_tasks")
               or _obiekt(m.get("quality")).get("language_tasks") for m in models):
            bullets.append("- **Dziedziny:** brak zwycięzcy dla historycznych agregatów "
                           "kod/języki — nie mają sparowanego CI; porównania grup w sekcji 1a.")
    else:
        # `_liczba` takze tutaj: `max()` po ["45.5", "100.0"] to MAX TEKSTOWY —
        # "45.5" > "100.0", bo '4' > '1'. Ranking wskazywalby gorszy model jako
        # najlepszy, a przy mieszance typow rzucal TypeError. Ciszej i grozniej niz
        # wyjatek: zly werdykt wyglada poprawnie.
        coding_rank = [(m, _liczba(_obiekt(m.get("quality")).get("coding_pct"))) for m in models
                       if _obiekt(m.get("quality")).get("coding_tasks")]
        coding_rank = [(m, v) for m, v in coding_rank if v is not None]
        if coding_rank:
            best = max(coding_rank, key=lambda t: t[1])[0]
            bullets.append(f"- **Opisowe maksimum w kompetencjach programistycznych** (kod, debug, dane, C#): "
                           f"`{best['name']}` — {_fmt(_obiekt(best.get('quality')).get('coding_pct'))}% z {_obiekt(best.get('quality')).get('coding_tasks')} zadań")
        lang_rank = [(m, _liczba(_obiekt(m.get("quality")).get("language_pct"))) for m in models
                     if _obiekt(m.get("quality")).get("language_tasks")]
        lang_rank = [(m, v) for m, v in lang_rank if v is not None]
        if lang_rank:
            best = max(lang_rank, key=lambda t: t[1])[0]
            bullets.append(f"- **Opisowe maksimum w językach (polski + angielski):** `{best['name']}` — "
                           f"{_fmt(_obiekt(best.get('quality')).get('language_pct'))}% z {_obiekt(best.get('quality')).get('language_tasks')} zadań")
    add("\n".join(bullets) if bullets else "_Brak danych do werdyktu._")
    add("")

    # -------------------------------------------------------------- wydajność
    def _zrodlo_klasa(src) -> str:
        """Konserwatywna klasyfikacja deklaracji, nie weryfikacja serwera."""
        if not isinstance(src, str):
            return "nieznane"
        s = src.strip().lower()
        if s == "brak":
            return "brak"
        if s == "mieszane":
            return "mieszane"
        if s == "serwer (timings)":
            return "timings"
        if s == "serwer (lm studio /api/v0 stats)":
            return "lmstudio"
        if s in ("szacunek z zegara (tokeny z usage)",
                 "przybliżenie (liczba fragmentów streamu)"):
            return "szacunek"
        return "nieznane"

    nazwy_zrodel = {"timings": "timings", "lmstudio": "LM Studio stats",
                    "szacunek": "szacunek", "brak": "brak",
                    "mieszane": "mieszane", "nieznane": "nieznane"}
    rows = []
    metric_rows = []
    sa_zrodla_metryk = False
    nazwy_metryk = {"serwer_timings": "timings serwera", "lmstudio_stats": "LM Studio stats",
                     "lmstudio_usage_ttft": "iloraz usage/TTFT", "szacunek_usage_zegar": "szacunek usage/zegar",
                     "szacunek_fragmenty_zegar": "szacunek fragmenty/zegar", "mieszane": "mieszane/niepełne"}
    def _opis_zrodla_metryki(v):
        return nazwy_metryk.get(v, "nieznane lub brak wartości") if isinstance(v, str) else "nieznane lub brak wartości"
    klasy = set()
    stara_deklaracja = False
    for m in models:
        sp = _obiekt(m.get("speed"))
        for prompt_name, value in _obiekt(sp.get("prompts")).items():
            data = _obiekt(value)
            nowe = sp.get("throughput_source_scope") == "measured_requests"
            zrodlo = data.get("throughput_source") if nowe else sp.get("throughput_source")
            klasa = _zrodlo_klasa(zrodlo)
            klasy.add(klasa)
            stara_deklaracja |= not nowe
            opis = nazwy_zrodel[klasa] + (" (rozgrzewka)" if not nowe else "")
            sa_zrodla_metryk |= "throughput_metric_sources" in data
            metryki = _obiekt(data.get("throughput_metric_sources"))
            metric_rows.append([m.get("name") or "?", prompt_name,
                                _opis_zrodla_metryki(metryki.get("prefill_tps")),
                                _opis_zrodla_metryki(metryki.get("decode_tps"))])
            rows.append([
                m.get("name") or "?", prompt_name,
                _fmt(data.get("prefill_tps"), ".1f"), _fmt(data.get("decode_tps"), ".1f"),
                _fmt(data.get("decode_tps_p90"), ".1f"), _fmt(data.get("decode_min"), ".1f"),
                human_ms(data.get("ttft_s")), _fmt(data.get("cpu_pct_median"), ".0f"),
                _fmt(data.get("rss_mb_max"), ".0f"), opis,
            ])

    if not rows:
        add("## 3. Wydajność (pomiary z warstwy jakości)")
    elif len(klasy) > 1 or "mieszane" in klasy:
        add("## 3. Wydajność (źródła mieszane)")
    elif klasy == {"szacunek"}:
        add("## 3. Wydajność (tok/s szacowane — deklarowane źródło)")
    elif klasy == {"lmstudio"}:
        add("## 3. Wydajność (deklaracja silnika LM Studio `/api/v0` stats)")
    elif klasy == {"timings"}:
        add("## 3. Wydajność (deklaracja timings serwera llama.cpp)")
    elif klasy == {"brak"}:
        add("## 3. Wydajność (brak deklarowanego źródła tok/s)")
    else:
        add("## 3. Wydajność (źródło nieznane)")
    add("")
    bez_prob = [str(m.get("name") or "?") for m in models
                if not _obiekt(_obiekt(m.get("speed")).get("prompts"))]
    if bez_prob:
        add("**Brak szczegółowych wyników speed** dla modeli: " + ", ".join(bez_prob) +
            ". Może to oznaczać pominiętą lub nieudaną warstwę albo niepełny zapis; "
            "sam brak tabeli nie rozstrzyga przyczyny.")
        add("")
    if rows:
        add("Źródło w tabeli jest ogólną deklaracją klienta dla danego promptu, "
            "nie oddzielnie dla prefill i decode; nie potwierdza obecności obu metryk "
            "ani niezależnie danych serwera. W bieżącym kliencie LM Studio `/api/v0` "
            "prefill jest wyliczany z `usage.prompt_tokens` i `stats.time_to_first_token` "
            "(TTFT), a nie bezpośrednio podany jako przepustowość. "
            "Szacunki klienta i pomiary silnika nie są porównywalne 1:1.")
        if stara_deklaracja:
            add("**Starszy format:** oznaczenie źródła dotyczy rozgrzewki i nie potwierdza "
                "źródła mierzonych prób.")
        add("")
        add(_md_table(
            ["Model", "Prompt", "prefill tok/s", "decode tok/s", "decode p90", "decode min",
             "TTFT", "CPU %", "RAM MB", "Źródło tok/s"], rows,
        ))
        if sa_zrodla_metryk:
            add("")
            add("**Osobne deklaracje źródeł metryk:** opis całej serii prób, nie źródła "
                "konkretnego elementu mediany. `mieszane/niepełne` obejmuje również "
                "częściowo brakujące lub nieznane źródła; brak deklaracji jest nieznany. "
                "Wpisy nie potwierdzają poprawności wartości ani danych serwera.")
            add(_md_table(["Model", "Prompt", "Źródło prefill", "Źródło decode"], metric_rows))
        if all(r[7] == "-" for r in rows):
            add("")
            add("_Kolumny CPU/RAM są puste, gdy procesu nie dało się próbkować: na Windows nie ma "
                "`ps -eo` (harness nie udaje wtedy pomiaru), a zdalny/inny proces nie jest widoczny. "
                "Nie wpływa to na tok/s._")
    else:
        # Zamiast samego „nie była uruchamiana” podajemy to, co warstwa jakosci
        # ZMIERZYLA: sumy tokenow, sredni decode i TTFT. Wczesniej te dane byly
        # w JSON, ale raport ich nie pokazywal — wygladalo, ze pomiaru nie ma.
        wiersze_tok = []
        for m in models:
            q = _obiekt(m.get("quality"))
            if not q.get("tokens_out_total"):
                continue
            wiersze_tok.append([
                m.get("name") or "?",
                f"{q.get('answered_tasks', 0)}/{q.get('total_tasks', 0)}",
                f"{q.get('tokens_in_total', 0):,}".replace(",", " "),
                f"{q.get('tokens_out_total', 0):,}".replace(",", " "),
                f"{(q.get('tokens_in_total') or 0) + (q.get('tokens_out_total') or 0):,}".replace(",", " "),
                _fmt(q.get("avg_decode_tps"), ".2f"),
                human_ms(q.get("avg_ttft_s")),
                human_ms(q.get("total_wall_s")),
            ])
        if wiersze_tok:
            add("**Pomiary z warstwy jakości** (per zadanie, nie z obiektu `timings` silnika):")
            add("")
            add(_md_table(
                ["Model", "Zadania", "tokeny wejściowe", "tokeny wyjściowe", "razem",
                 "śr. decode tok/s", "śr. TTFT", "czas łączny"],
                wiersze_tok))
            add("")
            add("_Brak szczegółowych wyników warstwy wydajności (`--layers speed`) w tym "
                "zestawieniu; same pomiary jakości nie są medianami z powtórzeń speed._")
        else:
            add("_Brak szczegółowych wyników warstwy wydajności w danych._")
    add("")

    # ------------------------------------------------------------------ jakość
    add("## 4. Jakość (zadania z rejestru, ocena automatyczna)")
    add("")
    add("Zakres: wiedza, rozumowanie, matematyka, logika (w tym zagadki), instrukcje, kod i debugowanie "
        "(testy uruchamiane realnie), analiza danych (pandas + SQL na sqlite), programowanie i clean code, "
        "C#/.NET + ASP.NET Core, polski, angielski, AWS, TypeScript, Terraform, Docker, JSON/XML/CSV/YAML, "
        "REST/OpenAPI, bash/Linux/regex, Git (polecenia wykonywane realnie), JavaScript (node), MSBuild, "
        "LLM/AI, fizyka, statystyka i prawdopodobieństwo, C/C++ i Java (kompilacja i uruchomienie), "
        "Python (wykonanie kodu), PowerShell, WinDbg, WinForms/WPF/WCF, Azure, GCP, gRPC, OLAP, "
        "hurtownie danych, ML, NuGet. "
        "Ocena częściowa jest możliwa (np. 0.5) przy zadaniach wieloczęściowych.")
    add("")
    # Niezależnie od obecności kategorii: także niepełne/połączone wyniki
    # mogą zawierać jawny brak potwierdzenia erase.
    for m in models:
        q = _obiekt(m.get("quality"))
        if q.get("context_isolation_ok") is False:
            note = q.get("context_reset_note") or "brak szczegółowej informacji o resecie"
            add(f"> **Izolacja kontekstu:** `{m.get('name') or '?'}` — **brak potwierdzenia "
                f"pełnego erase dla wszystkich odpowiedzi** ({q.get('context_cleared_tasks', 0)}/"
                f"{q.get('answered_tasks', 0)} według zapisanych flag). Powód w danych: {note}. "
                f"Brak potwierdzenia nie dowodzi obecności starego KV, a zapisane flagi "
                f"nie są niezależnym audytem serwera. Nie jest to dowód porównywalności wyników.")
            add("")
        elif q and q.get("context_isolation_ok") is not True:
            add(f"> **Izolacja kontekstu:** `{m.get('name') or '?'}` — **status nieznany**: "
                "brak poprawnej flagi logicznej w danych. Brak informacji nie dowodzi "
                "izolacji ani porównywalności; zapisane flagi nie są niezależnym audytem serwera.")
            add("")
    if cats:
        header = ["Model", "Razem"] + cats
        rows = []
        for m in models:
            q = _obiekt(m.get("quality"))
            if not q.get("by_category"):
                continue
            row = [m.get("name") or "?", f"**{_fmt(q.get('pct'))}%**"]
            for cat in cats:
                cat_data = q["by_category"].get(cat)
                row.append(_bar(cat_data["pct"]) if cat_data else "-")
            rows.append(row)
        add(_md_table(header, rows))
        add("")

        # tabela: dziedziny × ocena, tok/s, tokeny, czas (to samo, co w podsumowaniu konsoli)
        if any(_obiekt(m.get("quality")).get("by_domain") for m in models):
            add("#### Ocena, wydajność i koszt według dziedzin")
            add("")
            doms = sorted({d for m in models
                           for d in (_obiekt(m.get("quality")).get("by_domain") or {})})
            rows = []
            for d in doms:
                row = [d]
                for m in models:
                    q = _obiekt(m.get("quality"))
                    v = (q.get("by_domain") or {}).get(d)
                    row.append(f"{_fmt(v.get('pct'))}% ({v.get('count')})" if v else "-")
                # tokeny/czas per domena liczone z rekordów zadań (są w JSON)
                tok_in = tok_out = 0.0
                wall = 0.0
                tps: list[float] = []
                for m in models:
                    # `tasks` w pliku wynikowym bywa tekstem/None (uszkodzony wpis).
                    # Iterowanie po stringu liczy "tokeny" ze ZNAKOW, a `t.get` na
                    # stringu rzuca `AttributeError` — mimo że sama tabela domen
                    # jest juz bezpieczna (`_obiekt(m.get("quality"))`).
                    rekordy = _obiekt(m.get("quality")).get("tasks") or []
                    if not isinstance(rekordy, list):
                        continue
                    for t in rekordy:
                        if not isinstance(t, dict):
                            continue
                        if t.get("domain") != d or t.get("error"):
                            continue
                        tok_in += _liczba(t.get("tokens_in"), 0.0) or 0.0
                        tok_out += _liczba(t.get("tokens_out"), 0.0) or 0.0
                        wall += _liczba(t.get("wall_s"), 0.0) or 0.0
                        d_tps = _liczba(t.get("decode_tps"))
                        if d_tps:
                            tps.append(d_tps)
                row += [f"{tok_in:,.0f}".replace(",", " "), f"{tok_out:,.0f}".replace(",", " "),
                        f"{sum(tps) / len(tps):.1f}" if tps else "—", f"{wall:.0f} s"]
                rows.append(row)
            add(_md_table(["Dziedzina"] + [m.get("name") or "?" for m in models]
                          + ["tok wej", "tok wyj", "śr. tok/s", "czas"], rows))
            add("")

        # rozkład po skali B/E/M/H/V/U
        if any(_obiekt(m.get("quality")).get("by_level") for m in models):
            from .tasks import LEVELS

            add("#### Wyniki według poziomu trudności (B/E/M/H/V/U)")
            add("")
            rows = []
            for num in sorted(LEVELS):
                letter, name = LEVELS[num]
                row = [f"**{letter}** — {name}"]
                for m in models:
                    v = (_obiekt(m.get("quality")).get("by_level") or {}).get(str(num))
                    row.append(f"{_fmt(v.get('pct'))}% ({v.get('count')})" if v else "-")
                rows.append(row)
            add(_md_table(["Poziom"] + [m.get("name") or "?" for m in models], rows))
            add("")

        # v3: samoocena jako OSOBNA warstwa, z wagą skali trudności.
        if _ma_samoocene(models):
            add(V3_SEKCJA_SAMOOCENA)
            add("")
            for _wiersz in _wiersze_samooceny(models):
                add(_wiersz)
            from .tasks import LEVELS as _LEVELS_V3
            add("#### Samoocena według poziomu trudności (B/E/M/H/V/U)")
            add("")
            rows = []
            for num in sorted(_LEVELS_V3):
                letter, name = _LEVELS_V3[num]
                row = [f"**{letter}** — {name}"]
                for m in models:
                    v = (_obiekt(m.get("quality")).get("by_level") or {}).get(str(num)) or {}
                    sg = v.get("self_grade_pct")
                    row.append(f"{_fmt(sg)}%" if sg is not None else "—")
                rows.append(row)
            add(_md_table(["Poziom"] + [m.get("name") or "?" for m in models], rows))
            add("")

        # pełny rozkład po domenach (stat. = ocena przez analizę odpowiedzi, bez uruchomienia)
        has_domain = any(_obiekt(m.get("quality")).get("by_domain") for m in models)
        if has_domain:
            add("#### Wyniki według dziedzin")
            add("")
            doms = sorted({d for m in models
                           for d in (_obiekt(m.get("quality")).get("by_domain") or {})})
            header = ["Dziedzina"] + [m.get("name") or "?" for m in models]
            rows = []
            for d in doms:
                entries = [(_obiekt(m.get("quality")).get("by_domain") or {}).get(d) or {}
                           for m in models]
                is_static = any(e.get("static") for e in entries)
                is_mixed = any(e.get("mixed") for e in entries)
                znacznik = " `stat.`" if is_static else (" `stat. częściowo`" if is_mixed else "")
                row = [d + znacznik]
                for m in models:
                    v = (_obiekt(m.get("quality")).get("by_domain") or {}).get(d)
                    row.append(f"{_bar(v['pct'])} ({v['count']})" if v else "-")
                rows.append(row)
            add(_md_table(header, rows))
            add("")
            add("`stat.` — cała dziedzina oceniana przez analizę treści odpowiedzi (brak toolchaina). "
                "`stat. częściowo` — część zadań jest wykonywana (np. SQL w prawdziwym PostgreSQL), "
                "a zadania o mechanice działają na tekście. Reszta — realne wykonanie.")
            add("")

        # kompetencje programistyczne vs jezyki + trudnosc
        # ------------------------------------------------ przyciecia odpowiedzi
        # Model, ktory uderzyl w `max_tokens`, NIE zostal zmierzony uczciwie:
        # odpowiedz urywa sie w polowie zdania, a ocena dostaje „brak: ...”,
        # mimo ze model mogl znac odpowiedz. Bez tej sekcji raport wyglada
        # poprawnie, a wynik jest zanizony przez limit, nie przez jakosc.
        ciecia: list[tuple[str, int, int, int, int]] = []
        for m in models:
            zadania = _obiekt(m.get("quality")).get("tasks") or []
            if not zadania:
                continue
            # `max_tokens` jest w rekordzie od tej wersji; starsze przebiegi go nie maja,
            # wiec dla nich wystarczy sam `finish_reason == "length"` (silnik przerwal
            # z powodu dlugosci — to juz informacja o przycieciu).
            twarde = [t for t in zadania if t.get("finish_reason") == "length"
                      and (t.get("max_tokens") is None
                           or (t.get("tokens_out") or 0) >= (t["max_tokens"] - 2))]
            if twarde:
                bez_tresci = sum(1 for t in twarde
                                 if str(t.get("detail") or "").startswith("brak:"))
                ciecia.append((m.get("name") or "?", len(twarde), bez_tresci,
                               sum(1 for t in zadania if t.get("finish_reason") == "length"),
                               len(zadania)))
        if ciecia:
            add("### 4.0. Odpowiedzi przycięte limitem `max_tokens`")
            add("")
            add("Zadanie, w którym model dobił do `max_tokens`, mierzy limit, a nie wiedzę: "
                "odpowiedź urywa się w połowie zdania, a ocena widzi „brak: …”.")
            add("")
            add(_md_table(
                ["Model", "na limicie", "w tym bez wymaganej treści", "wszystkie `length`", "zadania"],
                [[n, str(t), str(b), str(w), str(z)] for n, t, b, w, z in ciecia]))
            add("")
            # UWAGA: wcześniej stało tu „Te punkty są zaniżone — lekarstwo: podnieś
            # max_tokens”. Audyt 143 przypadków z przebiegu 20261111-214702 pokazał,
            # że to błędna diagnoza: w 140/143 brakująca fraza nie pojawiała się
            # NIGDZIE w odpowiedzi — model pętlił się albo zbaczał z tematu, więc
            # większy limit dawał dłuższą złą odpowiedź. Limit podniesiono w 3
            # zadaniach, gdzie urwanie wypadło w środku bloku kodu.
            add("_Przycięcie bywa objawem, nie przyczyną — sprawdź, czy brakująca treść "
                "pojawia się gdziekolwiek w odpowiedzi. Jeśli nie, większy limit da dłuższą "
                "złą odpowiedź. Podnoś `max_tokens` tylko wtedy, gdy urwanie wypadło "
                "w środku bloku kodu/JSON._")
            add("")

        add("### 4.1. Kompetencje programistyczne vs języki")
        add("")
        rows = []
        for m in models:
            q = _obiekt(m.get("quality"))
            if q.get("coding_pct") is None or not q.get("coding_tasks"):
                continue
            by_lvl = q.get("by_level") or {}

            def _lvl(n):
                return _bar((by_lvl.get(str(n)) or {}).get("pct"))

            rows.append([
                m.get("name") or "?",
                _bar(q.get("coding_pct")),
                _bar(q.get("language_pct")),
                *[_lvl(n) for n in range(1, 7)],
            ])
        if rows:
            add(_md_table(["Model", "Kod+debug+dane+C#", "PL+EN",
                           "B", "E", "M", "H", "V", "U"], rows))
            add("")
            add("_Skala trudności: **B** basic, **E** easy, **M** middle, **H** hard, "
                "**V** very hard, **U** ultra hard. Pełne nazwy i liczebność: sekcja 6._")
            add("")
        # jawna informacja: które dziedziny były WYKONANE, a które oceniane statycznie
        static_doms, exec_doms = set(), set()
        for m in models:
            for dom, v in (_obiekt(m.get("quality")).get("by_domain") or {}).items():
                (static_doms if v.get("static") else exec_doms).add(dom)
        if static_doms:
            add(f"> **Uwaga o metodzie oceny:** dziedziny oznaczone jako *statyczne* "
                f"({', '.join(sorted(static_doms))}) są oceniane przez analizę treści odpowiedzi — "
                f"w tym środowisku nie ma `pwsh`, `windbg`, .NET Framework, Docker/Kubernetes, "
                f"Power BI ani Android SDK, więc odpowiedzi nie da się uruchomić. Pozostałe dziedziny "
                f"oceniamy przez **realne wykonanie**: kompilacja C/C++/Java/Kotlin, skrypt Pythona, "
                f"zapytanie w SQLite oraz w prawdziwym PostgreSQL 18 (PGlite/WASM).")
            add("")

        # szczegóły porażek
        add("### 4.2. Które zadania modelom nie wychodzą")
        add("")
        rows = []
        for m in models:
            q = _obiekt(m.get("quality"))
            for t in q.get("tasks", []):
                if "score" not in t:
                    rows.append([m.get("name") or "?", t.get("key", "?"), "brak `score`",
                                 "Brak pola; sprawdź oryginalne dane."])
                    continue
                score = t["score"]
                # Raport nie imputuje ani nie przelicza score. Scorer może przyjąć
                # także zapis tekstowy lub zastąpić brak/niepoprawną wartość zerem;
                # zaznaczamy je zamiast fałszywie twierdzić, że zadanie rozwiązano.
                if (isinstance(score, bool) or not isinstance(score, (int, float))
                        or not 0.0 <= score <= 1.0):
                    rows.append([m.get("name") or "?", t.get("key", "?"), "—",
                                 "score wymaga sprawdzenia w oryginalnych danych."])
                elif score < 1.0:
                    rows.append([m.get("name") or "?", t.get("key", "?"), _fmt(score),
                                 str(t.get("detail", ""))[:120].replace("\n", " ")])
        if rows:
            add(_md_table(["Model", "Zadanie", "Punkty", "Szczegół"], rows))
        else:
            add("_Wszystkie modele rozwiązały wszystkie zadania._")
        add("")
    else:
        add("_Warstwa jakości nie była uruchamiana._")
        add("")

    # ------------------------------------------------------------------- SWE
    add("## 5. mini-SWE (agent kodujący, styl SWE-bench/DeepSWE)")
    add("")
    add("Trzy mini-repozytoria z realnymi błędami (`slugify` — transliteracja PL, `password-policy` — reguły "
        "walidacji, `ledgerlite` — operacje na koncie z atomowością). Agent dostaje issue i budżet kroków; "
        "ocena = ukryte testy pytest dołożone do kopii katalogu po zakończeniu pracy.")
    add("")
    rows = []
    for m in models:
        s = _obiekt(m.get("swe"))
        if not s.get("repos"):
            continue
        for r in s["repos"]:
            rows.append(
                [
                    m.get("name") or "?",
                    r["repo"],
                    # Wada #52: „❌” przy padzie serwera twierdziło, że model
                    # nie naprawił kodu — a oceny w ogóle nie było.
                    ("—" if r.get("error_infra") else ("✅" if r["passed"] else "❌")),
                    # `0/0` znaczy „testów nie udało się uruchomić” (np. agent zepsuł
                    # import), a nie „zero na zero testów”. Wada #43.
                    # Wada #52: repo pominięte z powodu błędu serwera/modelu NIE ma
                    # oceny — pokazujemy powód, żeby „❌” nie znaczyło porażki modelu.
                    ("— błąd infrastruktury (poza mianownikiem)" if r.get("error_infra")
                     else (f"{r['grade']['tests_passed']}/{r['grade']['tests_total']}"
                           if r["grade"].get("zmierzone", True) else "nie zmierzono (błąd zbierania)")),
                    f"{r['steps_used']}/{r['steps_budget']}",
                    str(r.get("tokens_out") or 0),
                    human_ms(r.get("wall_s")),
                    "tak" if r.get("finished") else "nie",
                ]
            )
    if rows:
        add(_md_table(
            ["Model", "Repo", "Rozwiązane", "Testy", "Kroki", "Tokeny out", "Czas", "Zakończył sam"],
            rows,
        ))
        add("")
        add("### 5.1. Co poszło nie tak (pierwsze błędy testów)")
        add("")
        for m in models:
            for r in _obiekt(m.get("swe")).get("repos", []):
                if not r["passed"]:
                    tail = [ln for ln in r["grade"]["output"].splitlines() if "assert" in ln or "Error" in ln or "FAILED" in ln]
                    snippet = "\n".join(tail[:4]) or r["grade"]["output"][:400]
                    add(f"**{m.get('name') or '?'} / {r['repo']}**")
                    add("```")
                    add(snippet[:900])
                    add("```")
                    add("")
    else:
        add("_Warstwa mini-SWE nie była uruchamiana._")
        add("")

    # ---------------------------------------------------------------- metodyka
    add("## 6. Metodyka i reprodukcja")
    add("")
    if meta.get("app") == "localbench-autobench":
        add("**Ustawienia rodzica autobench:** poniższa migawka nie potwierdza "
            "ustawień poszczególnych dzieci ani wszystkich nadpisań warstw.")
        add("**Flagi serwera:** `config.server_args` może opisywać planowane flagi, "
            "a nie faktyczną konfigurację już działającego serwera; przy starcie "
            "może też pomijać dodatkowe argumenty. Również RunSpec nie jest "
            "niezależnym potwierdzeniem stanu serwera.")
    add(f"- temperature = {settings.get('temperature')}, seed = {settings.get('seed')}, "
        f"bazowy sufit tokenów (jakość) = {settings.get('max_tokens_quality')}")
    effort = settings.get("reasoning_effort")
    if effort in REASONING_EFFORTS:
        add(f"- Żądany `reasoning_effort`: `{effort}` (obsługa zależy od serwera i modelu).")
        budget = settings.get("reasoning_budget_tokens")
        if type(budget) is int and budget > 0:
            add(f"- Żądany `reasoning_budget_tokens`: {budget}; `max_tokens` w żądaniu to "
                "budżet bazowy plus budżet rozumowania.")
    add(f"- budżet mini-SWE: {settings.get('swe_budget_steps')} kroków, limit testów {settings.get('swe_test_timeout_s')} s")
    snapshots = [_obiekt(m.get("child_settings_snapshot")) for m in models]
    if any(s.get("source") == "child.meta.settings" and s.get("scope") == "original_child_only"
           for s in snapshots):
        import math

        def _temp(v):
            try:
                return str(v) if type(v) in (int, float) and math.isfinite(v) else "—"
            except OverflowError:
                return "—"

        dziecko_rows = []
        for m, snap in zip(models, snapshots):
            if snap.get("source") != "child.meta.settings" or snap.get("scope") != "original_child_only":
                dziecko_rows.append([str(m.get("name") or "?"), "—", "—", "brak"])
                continue
            vals = _obiekt(snap.get("values"))
            seed = vals.get("seed")
            seed_text = ("null" if "seed" in vals and seed is None else
                         str(seed) if type(seed) is int else "—")
            complete = snap.get("selected_fields_complete")
            status = "deklarowana pełna" if complete is True else "częściowa" if complete is False else "nieznana"
            dziecko_rows.append([str(m.get("name") or "?"), _temp(vals.get("temperature")), seed_text, status])
        add("")
        add("**Deklaracje ustawień pierwotnego dziecka:** tylko wybrane pola z jego JSON; "
            "nie potwierdzają wykonanych żądań ani ustawień później dołączonych warstw i zadań. "
            "Kompletność dotyczy wyłącznie wybranych pól w obsługiwanych typach, nie ich semantyki.")
        add(_md_table(["Model", "Temperature", "Seed", "Migawka"], dziecko_rows))
        add("")
    options = _obiekt(meta.get("requested_run_options"))
    child_options = [_obiekt(m.get("child_run_options")) for m in models]
    def _swe_option(values):
        if "swe_steps" not in values:
            return "—"
        steps = values["swe_steps"]
        return "null" if steps is None else str(steps) if type(steps) is int else "—"
    if options.get("scope") == "original_run_only" and "swe_steps" in options:
        add(f"- Żądany `swe_steps` pierwotnego przebiegu: {_swe_option(options)}.")
        add("  Ten zapis nie potwierdza wykonania ani parametrów warstw dołączonych później; "
            "`null` oznacza brak jawnego override, `—` brak poprawnej deklaracji.")
    if any(o.get("source") == "child.meta.requested_run_options" and o.get("scope") == "original_child_only"
           for o in child_options):
        rows = []
        for m, opt in zip(models, child_options):
            values = (_obiekt(opt.get("values")) if opt.get("source") == "child.meta.requested_run_options"
                      and opt.get("scope") == "original_child_only" else {})
            rows.append([str(m.get("name") or "?"), _swe_option(values)])
        add("")
        add("**Żądany `swe_steps` pierwotnego dziecka:** zapis nie potwierdza wykonania "
            "ani warunków warstw dołączonych później. `null` oznacza brak jawnego override, "
            "`—` brak poprawnej deklaracji.")
        add(_md_table(["Model", "Żądany swe_steps"], rows))
        add("")
    add("- W bieżącej implementacji `run_all` następuje próba rozgrzewki runnera, "
        "a potem oddzielna rozgrzewka speed przed mierzonymi seriami; samo `run_speed` "
        "wykonuje tylko swoją rozgrzewkę. Mediana dotyczy dostępnych prób; zapis "
        "nie dowodzi stanu cache, załadowania modelu ani historii wcześniejszych żądań serwera.")
    add("- sposób oceny zależy od zadania: część odpowiedzi jest oceniana statycznie, "
        "a część zadań używa wykonania lub kompilacji i testów")
    add("- zapisane odpowiedzi B mogą być ucięte; metadane obcięcia są dostępne w nowych rekordach. "
        "Sam zapis nie gwarantuje pełnej treści ani pełnego audytu, także rozumowania")
    add("")
    add("Reprodukcja:")
    add("")
    add("```bash")
    add("./run_all.sh            # pełny przebieg: wydajność + jakość + mini-SWE")
    add("python -m localbench run --only nazwa-modelu --layers quality")
    add("```")
    add("")

    # -------------------------------------------------------------- ograniczenia
    add("## 7. Ograniczenia (czytaj przed wyciąganiem wniosków)")
    add("")
    # total_tasks = liczba zapisanych rekordów, niekoniecznie liczba ocenionych,
    # wybranych ani stan aktualnego rejestru. Cudze pliki bywają uszkodzone.
    def _liczba_rekordow(v):
        if type(v) is int:
            return v if v >= 0 else None
        if isinstance(v, str) and v.strip().isascii() and v.strip().isdigit():
            try:
                return int(v.strip())
            except ValueError:
                return None
        return None
    liczby = [_liczba_rekordow(_obiekt(m.get("quality")).get("total_tasks")) for m in models]
    liczby = [n for n in liczby if n is not None]
    try:
        _rejestr = len(__import__("localbench.tasks", fromlist=["TASKS"]).TASKS)
    except Exception:                                  # noqa: BLE001
        _rejestr = None
    if liczby:
        add(f"- Maksymalna deklarowana liczba zapisanych rekordów `total_tasks` wśród modeli: "
            f"`{max(liczby)}`. Nie musi być jednakowa dla modeli ani oznaczać liczby "
            "zadań ocenionych lub planowanych.")
    else:
        add("- Brak poprawnej deklaracji liczby rekordów `total_tasks`; liczba zadań "
            "jakościowych jest nieznana.")
    if _rejestr is not None:
        add(f"- W **aktualnym rejestrze** jest {_rejestr} zadań; sama różnica względem "
            "zapisu nie dowodzi pominięć infrastrukturalnych, zakresu wyboru ani "
            "wersji zestawu użytej do pomiaru.")
    add("- Wynik jakości jest **sygnałem, nie wyrokiem** — porównaj wspólne zadania, "
        "pokrycie i warunki; liczba rekordów sama nie dowodzi porównywalności.")
    add("- mini-SWE to 3 małe repo (kilkadziesiąt linii kodu), a nie 113 zadań DeepSWE; trudność jest niższa, "
        "ale format (agent + ukryte testy) jest ten sam.")
    add("- Wyniki tok/s zależą od kwantyzacji, `--threads`, `-ngl`, `--ctx-size` i obciążenia maszyny.")
    add("- Bieżący klient może przeoczyć zdarzenie SSE z `error` przy HTTP 200; "
        "pusta lub częściowa odpowiedź może wtedy zostać oceniona. Sprawdź logi serwera "
        "i podejrzane odpowiedzi; sam raport nie dowodzi, czy taki błąd wystąpił.")
    add("- Modele z trybem rozumowania (thinking) zużywają tokeny na reasoning — porównuj je z włączonym "
        "i wyłączonym trybem osobno, bo inaczej wypadają nieuczciwie w pomiarach czasu.")
    add("- Przy ważnych decyzjach powtórz `--layers quality` i porównaj warunki oraz zmienność. "
        "Powtórzenia nie dowodzą niezależności ani poprawności ocen.")
    add("")

    return "\n".join(lines)


def save_markdown(text: str, out_path: str) -> str:
    """Zapisz już wyrenderowany raport; zapis nie jest atomowy."""
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text)
    return out_path


def write_markdown(results: dict, out_path: str, *, comparison_pair: tuple[str, str] | None = None,
                   comparison_precomputed: dict | None = None) -> str:
    text = render_markdown(results, comparison_pair=comparison_pair,
                           comparison_precomputed=comparison_precomputed)
    return save_markdown(text, out_path)


def save_json(results: dict, out_path: str) -> str:
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        json.dump(results, fh, ensure_ascii=False, indent=2)
    return out_path


def default_paths(results_dir: str) -> tuple[str, str]:
    stamp = now_stamp()
    json_path = os.path.join(results_dir, f"bench-{stamp}.json")
    md_path = os.path.join(results_dir, f"raport-{stamp}.md")
    return json_path, md_path
