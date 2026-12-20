"""PRESENTATION warstwy jakości (#88, P2 oceny zewnętrznej).

Ocena: „quality.py combines grading dispatch, scheduling, persistence,
summaries and progress output" i „gradually extract scheduling/storage/
presentation ... while preserving working behavior".

Kod przeniesiono DOSŁOWNIE (bez przepisywania logiki). `quality.py` zachowuje
wszystkie dotychczasowe nazwy jako aliasy, więc `run_quality()` i testy
patchujące `quality._progress_line` widzą identyczne API.

Jedyna świadoma zmiana: `_kolor()` woła `quality._use_color()` zamiast
lokalnej `_use_color()`. Dzięki temu `monkeypatch.setattr(quality,
"_use_color", ...)` (test wyrównania kolumn z kolorami) nadal działa, mimo że
implementacja mieszka tutaj. Import jest leniwy, więc nie ma cyklu.
"""
from __future__ import annotations

import os
import re
import sys
import time

from .scoring import (PASS_THRESHOLD, _level_of, _score_of, effective_score,
                      score_pct, weight_factor, self_grade_value,
                      self_grade_weighted_pct)
from .util import median


def _kolor() -> bool:
    # Leniwy import: quality importuje progress na górze, więc w czasie
    # wywołania moduł quality jest już w pełni załadowany.
    from . import quality
    return bool(quality._use_color())


_ansi_re = __import__("re").compile(r"\x1b\[[0-9;]*m")


def _fmt_eta(seconds: float | None) -> str:
    """Szacowany czas do końca przebiegu: 45s / 12m 30s / 1h 05m."""
    if seconds is None or seconds != seconds or seconds == float("inf"):
        return "—"
    return _fmt_dur(seconds)


def _fmt_dur(seconds: float | None) -> str:
    """Czas w formie 12s / 3m 05s / 1h 07m."""
    if seconds is None:
        return "—"
    seconds = max(0, int(round(seconds)))
    if seconds < 60:
        return f"{seconds}s"
    if seconds < 3600:
        return f"{seconds // 60}m {seconds % 60:02d}s"
    return f"{seconds // 3600}h {seconds % 3600 // 60:02d}m"


def _tabela(headers: list[str], rows: list[list[str]],
            lewe: tuple[int, ...] = (0,)) -> list[str]:
    """Tabela o szerokościach wyliczonych z DANYCH, nie z założeń.

    Wada zgłoszona z Windows/WSL: stałe formatowanie (`{dom:<17}`, `{czas:>7}`)
    rozjeżdżało kolumny, gdy nazwa dziedziny była dłuższa niż 17 znaków albo
    czas/tokeny przekraczały zarezerwowaną szerokość. Nagłówek i wiersze
    przechodzą przez ten sam kod, więc zawsze mają identyczną szerokość.
    """
    szer = [len(h) for h in headers]
    for row in rows:
        for i, komorka in enumerate(row):
            szer[i] = max(szer[i], len(komorka))
    out = []
    for komorki in [headers, *rows]:
        out.append("    " + "  ".join(
            kom.ljust(szer[i]) if i in lewe else kom.rjust(szer[i])
            for i, kom in enumerate(komorki)))
    return out


# Znaczniki zaliczenia: + pełny punkt, ± częściowy, - zero, ! błąd, ~ pominięte.
MARK_PASS, MARK_PART, MARK_FAIL = "+", "±", "-"

MARK_ERR, MARK_SKIP = "!", "~"
COLOR = {
    MARK_PASS: "\033[92m",     # zielony
    MARK_PART: "\033[93m",     # żółty
    MARK_FAIL: "\033[91m",     # czerwony
    MARK_ERR: "\033[95m",      # magenta
    MARK_SKIP: "\033[90m",     # szary
}
RESET = "\033[0m"
BELOW_THRESHOLD_COLOR = "\033[38;5;166m"  # ciemny pomarańcz

# Kolory poziomów trudności — gradient od „spokojnego" do „alarmowego".
# Dobór nie jest przypadkowy: B/E to zieleń i turkus („model to potrafi”),
# M/H żółć i pomarańcz („tu się zaczyna robota”), V/U czerwień i magenta
# („tu modele padają”). Dzięki temu łamią się one w tym samym miejscu,
# w którym łamie się wynik — na H/V.
LEVEL_COLOR = {
    "B": "\033[92m",   # jasny zielony
    "E": "\033[36m",   # turkus / cyjan
    "M": "\033[93m",   # żółty
    "H": "\033[38;5;208m",   # pomarańcz (256 kolorów; fallback niżej)
    "V": "\033[91m",   # czerwony
    "U": "\033[95m",   # magenta
}
LEVEL_COLOR_FALLBACK = {
    "H": "\033[33m",   # gdy terminal nie zna 256 kolorów — zwykły żółty
}


def _level_paint(letter: str) -> str:
    """Koloruje literę poziomu. W razie braku kolorów zwraca literę bez zmian."""
    if not _kolor():
        return letter
    code = LEVEL_COLOR.get(letter)
    if not code:
        return letter
    if letter == "H" and not _supports_256():
        code = LEVEL_COLOR_FALLBACK["H"]
    return f"{code}{letter}{RESET}"


def _supports_256() -> bool:
    """Czy terminal obsługuje 256 kolorów (Windows Terminal tak, stare cmd nie)."""
    term = (os.environ.get("TERM") or "").lower()
    if os.environ.get("COLORTERM"):
        return True
    if os.environ.get("WT_SESSION") or os.environ.get("TERM_PROGRAM"):
        return True                      # Windows Terminal / VS Code / iTerm
    return "256" in term or term.startswith(("xterm", "screen", "tmux"))

# Kolumna `test` = wynik TEGO zadania (+, ± NN%, -, !, ~),
# kolumna `wynik` = ocena modelu ze WSZYSTKICH ukończonych zadań (średnia narastająca).
# Jedno źródło prawdy dla szerokości: nagłówek i wiersze buduje TA SAMA lista.
# Wcześniej nagłówek i wiersz miały szerokości wpisane osobno i „wynik śr” (8 znaków)
# przekraczał założone 7 — nagłówek był o znak dłuższy od danych i tabela się rozjeżdżała.
def _ansi_pad(text: str, width: int, align: str = "<") -> str:
    """Dopełnia tekst do `width` licząc WIDOCZNE znaki, nie kody ANSI.

    Bez tego `f"{kolorowany_tekst:<5}"` liczy sekwencje \x1b[92m i \x1b[0m jako znaki;
    kolumna robi się szersza niż nagłówek i cała tabela się rozjeżdża (dokładnie ten
    błąd zgłosił użytkownik: brak odstępu i wyrównania przy `test`).
    """
    visible = _ansi_re.sub("", text)
    pad = max(0, width - len(visible))
    if align == ">":
        return " " * pad + text
    if align == "^":
        left = pad // 2
        return " " * left + text + " " * (pad - left)
    return text + " " * pad


def _use_color() -> bool:
    """Kolory tylko na prawdziwym terminalu — do pliku logu i w testach leci czysty tekst.

    Na Windows 10+ ANSI działa po włączeniu trybu VT; starsze konsole (i cmd.exe bez
    tej flagi) pokazywałyby `←[92m` zamiast koloru, więc sprawdzamy system i terminal.
    """
    if os.environ.get("NO_COLOR"):
        return False
    if os.environ.get("FORCE_COLOR"):
        return True
    if os.name == "nt" and not os.environ.get("WT_SESSION") and not os.environ.get("TERM_PROGRAM"):
        return False          # stara konsola Windows bez obsługi ANSI
    try:
        return sys.stdout.isatty()
    except Exception:
        return False


def _mark(record: dict | None) -> str:
    if not record:
        return " "
    detail = str(record.get("detail") or "")
    if detail.startswith("POMINIĘTO"):
        return MARK_SKIP
    if record.get("error"):
        return MARK_ERR
    score = record.get("score") or 0.0
    # Próg klasyfikuje wynik niezależnie od punktacji i wyglądu kolumny `test`.
    if score < PASS_THRESHOLD:
        return MARK_FAIL
    if score >= 0.999:
        return MARK_PASS
    return MARK_PART


# Szerokość kolumny „#” musi pomieścić: index/total + spację + 3 znaki procentu.
# Liczymy ją z liczby ZADAŃ w rejestrze (z zapasem 10×), bo `_progress_render`
# obcina komórki do szerokości — przy 760+ zadaniach 12 znaków już nie wystarczało
# i początek wiersza ucinał się do „1352/1455  9”.
def _szerokosc_numeru() -> int:
    try:
        from .tasks import TASKS

        n = len(TASKS) or 999
    except Exception:            # import w trakcie rejestracji
        n = 999
    d = len(str(n * 10))
    return 2 * d + 1 + 4       # index/total + spacja + „100%”


PROGRESS_COLUMNS = [
    ("#", _szerokosc_numeru(), ">"),
    ("poz", 3, "^"),
    ("zadanie", 24, "<"),
    ("dziedzina", 12, "<"),
    ("test", 7, "^"),
    ("wynik śr", 9, ">"),
    ("tok/s", 8, ">"),     # realny Bielik: 26.4; artefakty atrapy: 6 cyfr — musi się mieścić
    ("tok wy", 6, ">"),    # `123` dokładne / `~7` oszacowane / `—` brak
    ("czas", 6, ">"),
    ("łącznie", 7, ">"),
    ("ETA", 8, ">"),
    # v3: OSOBNA samoocena. Kolumna 1 = samoocena TEGO zadania,
    # kolumna 2 = skumulowany wynik wg skali trudności (sqrt(LEVEL_WEIGHT)).
    ("samoocena", 10, ">"),
    ("sam.waż.", 10, ">"),
    ("pew.", 4, ">"),
]


def _progress_render(cells: list[str]) -> str:
    """Składa wiersz z komórek według PROGRESS_COLUMNS.

    Każda komórka jest **obcinana** do swojej szerokości i dopełniana do niej, więc
    wiersz ma zawsze tyle samo znaków co nagłówek — niezależnie od długości danych.
    Bez obcinania jeden długi klucz zadania rozjeżdżałby całą tabelę.
    """
    out = []
    # Archiwalne wywołania z 11 komórkami: brakujące kolumny v3 zostawiamy
    # puste, żeby szerokość wiersza zgadzała się z nagłówkiem, a myślnik
    # nadal oznaczał wyłącznie BRAK DANYCH w kolumnach starszych.
    for i, (_, width, align) in enumerate(PROGRESS_COLUMNS):
        text = str(cells[i] if i < len(cells) else "")
        visible = _ansi_re.sub("", text)
        if len(visible) > width:
            codes = _ansi_re.findall(text)
            body = visible[:width]
            if codes:
                # zachowaj kolor: pierwszy kod przed treścią, reset po niej.
                # Wcześniej sklejałem WSZYSTKIE kody na początek (kolor+reset+treść),
                # przez co reset gasił kolor, zanim tekst się pojawił.
                kolor = codes[0] if codes[0] != RESET else ""
                text = f"{kolor}{body}{RESET}" if kolor else body
            else:
                text = body
        out.append(_ansi_pad(text, width, align))
    return "  " + "  ".join(out)


PROGRESS_HEADER = _progress_render([label for label, _, _ in PROGRESS_COLUMNS])


def _progress_header() -> None:
    """Nagłówek kolumn — raz na starcie i cyklicznie z `_progress_line`."""
    print(PROGRESS_HEADER, flush=True)


def _progress_line(index: int, total: int, task, records: list[dict],
                   t_start: float, csum_sq: float, last: dict | None = None,
                   header_every: int = 25, eta_model=None) -> None:
    """Jedna linia na UKOŃCZONE zadanie (drukowana po jego wykonaniu).

    Kolumny: numer, poziom (litera), klucz, dziedzina, **wynik testu** (+, ±, -, !, ~),
    **ocena modelu w %**, tok/s TEGO zadania, tokeny, czas.

    Kolejność ma znaczenie: wcześniejsza wersja drukowała wiersz PRZED uruchomieniem
    zadania, więc kolumny `test`/`tok/s` opisywały zadanie poprzednie, a pierwszy
    wiersz był pusty. Teraz wiersz powstaje po ocenie i dotyczy tego samego zadania.
    """
    from .tasks import level_letter

    done = [r for r in records if not r.get("error")]
    errs = len(records) - len(done)
    # Narastająca ocena: punkty ważone / możliwe punkty ważone, bez błędów infra.
    incl = score_pct(done) if done else None       # ten sam wzór co summarize()
    elapsed = time.perf_counter() - t_start
    color = _kolor()

    # nagłówek cyklicznie: co `header_every` UKOŃCZONYCH zadań (nie co indeks),
    # bo wiersz drukujemy po wykonaniu — inaczej ostatni wiersz wypadałby bez nagłówka
    if index <= total and len(records) > 1 and (len(records) - 1) % max(1, header_every) == 0:
        print("", flush=True)
        print(PROGRESS_HEADER, flush=True)

    if index > total or task is None:            # linia domykająca
        avg = score_pct(done) if done else None
        print("  " + "─" * len(PROGRESS_HEADER.strip()), flush=True)
        print(f"  [{total}/{total}]  ukończono"
              + (f"  |  średnia {avg:.2f}%" if avg is not None else "")
              + f"  |  {_fmt_dur(elapsed)}"
              + (f"  |  błędów: {errs}" if errs else ""), flush=True)
        return

    lvl = getattr(task, "level", 0) or 0
    letter = _level_paint(level_letter(lvl))
    mark = _mark(last)
    rec = last or {}
    score = rec.get("score")

    # Kolumna „test”: wynik TEGO zadania. Procent tylko przy częściowym — przy `+`
    # i `-` sam znak wystarcza, a „+ 100%” to szum w każdej linii.
    # Kolumna „wynik śr.”: **średnia narastająca ze wszystkich ukończonych zadań**.
    # Rekordy z error=True nie wchodzą do mianownika — identycznie jak w summarize(),
    # żeby ostatni wiersz zgadzał się z podsumowaniem przebiegu co do 0,1%.
    below_threshold = mark == MARK_FAIL and score is not None and 0 < score < PASS_THRESHOLD
    if below_threshold or mark == MARK_PART:
        test_raw = f"{MARK_PART} {100 * (score or 0):.0f}%"
    else:
        test_raw = mark
    code = COLOR.get(mark) if color else None
    if color and below_threshold:
        code = BELOW_THRESHOLD_COLOR if _supports_256() else "\033[33m"
    # Renderowanie mierzy widoczne znaki, ignorując kody ANSI.
    test_txt = f"{code}{test_raw}{RESET}" if code else test_raw

    if incl is not None:
        wynik_txt = f"{incl:.2f}%"            # narastająca ocena modelu, 2 miejsca (także 0.00%!)
    else:
        wynik_txt = "—"                        # nic jeszcze nie ukończono

    tps = rec.get("decode_tps")
    tok = rec.get("tokens_out")
    wall = rec.get("wall_s")

    # ── czas łączny i ETA ────────────────────────────────────────────────
    walls = [r.get("wall_s") for r in records if r.get("wall_s") is not None]
    total_s = sum(walls)
    left = max(0, total - index)

    # ETA liczone z MODELU KOSZTU, nie z „średniej z tego, co już poszło”.
    # Stara metoda (średnia × ile zostało) myliła przy nierównej kolejności:
    # na starcie trafiały się same tanie zadania → ETA zaniżona, pod koniec
    # (blok C/C++ i SQL) → ETA zawyżona. Tu mnożymy koszt POZOSTAŁYCH zadań
    # przez skalibrowane sekundy-na-jednostkę, więc zmiana rodzaju zadań
    # przesuwa obie strony ułamka i ETA się nie rozjeżdża.
    eta_s = eta_model.eta_s() if eta_model is not None else None
    if eta_s is None:
        # fallback (brak modelu): stara metoda, ale z zegara — nigdy nie „0”
        eta_s = (total_s / len(walls) * left) if walls else None
        if eta_s is None and elapsed > 0 and index:
            eta_s = elapsed / index * left

    # kolumna „#”: numer/total ORAZ procent ukończenia wszystkich zadań przebiegu,
    # np. `136/681  20%` — od razu widać, jak daleko jesteś w CAŁYM benchmarku
    pct_done = round(100.0 * index / total) if total else 0
    # Szerokość kolumny MUSI wystarczyć na pełny numer, bo `_progress_render` obcina
    # do `width` znaków: przy 1573 zadaniach i 12 znakach szerokości „1352/1573 100%”
    # (14 znaków) ucinało się do „1352/1455  9” — czyli pokazywało ZŁY numer i procent.
    # Dobieramy szerokość do `total`, a nie odwrotnie.
    num_txt = f"{index:>{len(str(total))}}/{total:<{len(str(total))}} {pct_done:>3}%"

    # tokeny: `123` = dokładne z serwera, `~7` = oszacowane (serwer nie podał usage),
    # `—` = brak danych. Rozróżnienie ma znaczenie: oszacowanie to liczba fragmentów SSE,
    # a nie tokenów modelu — może być zawyżone nawet kilkukrotnie.
    if tok is None:
        tok_txt = "—"
    elif rec.get("tokens_estimated"):
        tok_txt = f"~{tok}"
    else:
        tok_txt = str(tok)

    # v3: samoocena zadania i narastający wynik ważony poziomem. Brak
    # pomiaru zostaje pusty — myślnik rezerwujemy dla BRAKU danych.
    sg_last = self_grade_value(rec)
    sg_cum = self_grade_weighted_pct(done)
    sg_txt = f"{sg_last:.1f}%" if sg_last is not None else ""
    sgc_txt = f"{sg_cum:.1f}%" if sg_cum is not None else ""

    # Pewność deklarowana w kanale A, w skali 0–1; brak pomiaru zostaje pusty jak samoocena.
    confidence = rec.get("channel_a_confidence")
    confidence_txt = ""
    if type(confidence) in (int, float) and 0 <= confidence <= 1:
        confidence_txt = f"{confidence:.0%}"

    print(_progress_render([
        num_txt,
        letter,
        task.key[:24],
        task.domain[:12],
        test_txt,
        wynik_txt,
        (f"{tps:.1f}" if tps is not None else "—"),
        tok_txt,
        _fmt_dur(wall),
        _fmt_dur(total_s),
        (_fmt_eta(eta_s) if left else "—"),
        sg_txt,
        sgc_txt,
        confidence_txt,
    ]), flush=True)


def _print_run_summary(records: list[dict], elapsed_s: float) -> None:
    """Podsumowanie po przebiegu: wydajność, tokeny, czas i rozbicie na dziedziny/poziomy.

    To jest miejsce na „ETA” i „średnią” — w logu wierszowym tylko by się powtarzały.
    """
    from .tasks import level_letter, level_name

    answered = [r for r in records if not r.get("error")]
    if not answered:
        print("  Brak zaliczonych odpowiedzi — nie ma czego podsumować.", flush=True)
        return

    # wagi poziomów: trudniejsze zadania ważą więcej (pierwiastek wagi)
    # `.get()` — ta funkcja jest wołana także na rekordach Z PLIKU, gdzie pola
    # mogą brakować (`KeyError: 'score'` kładł całe podsumowanie).
    suma = sum(effective_score(r.get("score"), r.get("level")) for r in answered)
    mozliwe = sum(weight_factor(r.get("level")) for r in answered)
    pct = 100.0 * suma / mozliwe if mozliwe else 0.0
    suma_bez_wag = sum(effective_score(r.get("score")) for r in answered)
    # `passed`/`partial`/`failed` to kubełki PO PROGU: ± oznacza >= 67%, ale < 100%
    # Normalizacja jak w `effective_score`: „0.999" w pliku to nie błąd, tylko inny zapis.
    _s = _score_of
    passed = sum(1 for r in answered if _s(r) >= 0.999)
    partial = sum(1 for r in answered if PASS_THRESHOLD <= _s(r) < 0.999)
    failed = len(answered) - passed - partial
    errs = sum(1 for r in records if r.get("error") and not str(r.get("detail", "")).startswith("POMINIĘTO"))
    skips = sum(1 for r in records if str(r.get("detail", "")).startswith("POMINIĘTO"))

    tok_in = sum(int(r.get("tokens_in") or 0) for r in records)
    tok_out = sum(int(r.get("tokens_out") or 0) for r in records)
    n_in = sum(1 for r in records if r.get("tokens_in") is not None)
    tps = [r["decode_tps"] for r in answered if r.get("decode_tps")]
    avg_tps = sum(tps) / len(tps) if tps else None
    med_tps = median(tps) if tps else None
    tps_out = (tok_out / elapsed_s) if elapsed_s > 0 else None

    print("", flush=True)
    print("  " + "═" * 76, flush=True)
    print("  PODSUMOWANIE PRZEBIEGU (szczegóły modelu — tabela porównawcza na końcu)", flush=True)
    print("  " + "═" * 76, flush=True)
    # Jedna definicja: `score`/`max` = sumy WAŻONE, `pct` = 100·score/max.
    # Wiersz „Ocena (bez wag)” używa tej samej punktacji bez wag poziomów.
    print(f"  Ocena (wazona):   {pct:.2f}%   ({suma:.2f} / {mozliwe:.2f} pkt)", flush=True)
    print(f"  Ocena (bez wag):  {100.0 * suma_bez_wag / len(answered):.2f}%"
          f"   ({suma_bez_wag:.2f} / {len(answered)} zad.)", flush=True)
    # v3: samoocena jest osobną warstwą — NIE dodajemy jej do oceny powyżej.
    sg_sr = self_grade_weighted_pct(answered)
    sg_plasko = None
    vals = [self_grade_value(r) for r in answered]
    vals = [v for v in vals if v is not None]
    if vals:
        sg_plasko = sum(vals) / len(vals)
    if sg_sr is not None or sg_plasko is not None:
        print(f"  Samoocena (osobna): średnia {(f'{sg_plasko:.2f}%' if sg_plasko is not None else '—')}"
              f" | wg skali trudności {(f'{sg_sr:.2f}%' if sg_sr is not None else '—')}"
              f" | waga w rankingu 0.0", flush=True)
    print(f"  Zaliczone:        + {passed}    ± {partial}    - {failed}"
          + (f"    ! {errs}" if errs else "") + (f"    ~ {skips}" if skips else ""), flush=True)
    print("", flush=True)
    print("  Wydajność", flush=True)
    print(f"    średnia generacji:  {(f'{avg_tps:.1f}' if avg_tps else '—')} tok/s"
          f"   (mediana {f'{med_tps:.1f}' if med_tps else '—'} tok/s)", flush=True)
    print(f"    efektywne:          {(f'{tps_out:.1f}' if tps_out else '—')} tok/s"
          f"   (wszystkie wyjściowe / cały czas)", flush=True)
    print(f"    tokeny wejściowe:   {tok_in:,}".replace(",", " ")
          + (f"   (z {n_in}/{len(records)} zadań)" if n_in < len(records) else ""), flush=True)
    print(f"    tokeny wyjściowe:   {tok_out:,}".replace(",", " "), flush=True)
    ttft = [r["ttft_s"] for r in answered if r.get("ttft_s")]
    if ttft:
        print(f"    TTFT:               średnio {sum(ttft) / len(ttft):.2f} s, "
              f"mediana {median(ttft):.2f} s", flush=True)
    print(f"    czas łączny:        {_fmt_dur(elapsed_s)}"
          f"   ({elapsed_s / len(answered):.1f} s / zadanie)", flush=True)

    # dziedziny
    aggr: dict[str, dict] = {}
    for r in answered:
        d = aggr.setdefault(r.get("domain") or "?", {"score": 0.0, "n": 0, "tok_out": 0, "tps": [], "wall": 0.0})
        d["score"] += effective_score(r.get("score"), r.get("level"))
        d["mozliwe"] = d.get("mozliwe", 0.0) + weight_factor(r.get("level"))
        d["n"] += 1
        d["tok_out"] += int(r.get("tokens_out") or 0)
        d["wall"] += r.get("wall_s") or 0
        if r.get("decode_tps"):
            d["tps"].append(r["decode_tps"])
    print("", flush=True)
    print("  Dziedziny (posortowane po ocenie malejąco)", flush=True)

    def _procent(d: dict) -> float:
        """Ocena WAŻONA domeny — dokładnie to, co widać w kolumnie «ocena»."""
        return 100.0 * d["score"] / d["mozliwe"] if d.get("mozliwe") else 0.0

    wiersze: list[list[str]] = []
    # Sortuj po TYM, co jest w kolumnie „ocena” (procent ważony), a nie po
    # surowych punktach na zadanie. Wcześniej `-score/n` stawiał domenę samych
    # zadań H z 90% NAD domeną samych B ze 100% (H ma większą wagę), czyli
    # tabela zapowiadała „ocena malejąco”, a pokazywała co innego.
    # Drugi człon klucza (nazwa) daje stabilną kolejność przy remisie.
    for dom, d in sorted(aggr.items(), key=lambda kv: (-_procent(kv[1]), kv[0])):
        mtps = sum(d["tps"]) / len(d["tps"]) if d["tps"] else None
        wiersze.append([
            dom,
            f"{_procent(d):.2f}%",
            str(d["n"]),
            f"{mtps:.1f}" if mtps is not None else "—",
            f"{d['tok_out']:,}".replace(",", " "),
            _fmt_dur(d["wall"]),
        ])
    for linia in _tabela(["dziedzina", "ocena", "zadań", "tok/s", "tok wyj", "czas"],
                         wiersze):
        print(linia, flush=True)

    # poziomy trudności
    lv: dict[int, dict] = {}
    for r in answered:
        k = _level_of(r)
        e = lv.setdefault(k, {"score": 0.0, "n": 0, "tok_out": 0, "wall": 0.0})
        e["score"] += effective_score(r.get("score"), r.get("level"))
        e["mozliwe"] = e.get("mozliwe", 0.0) + weight_factor(r.get("level"))
        e["n"] += 1
        e["tok_out"] += int(r.get("tokens_out") or 0)
        e["wall"] += r.get("wall_s") or 0
    print("", flush=True)
    print("  Poziomy trudności", flush=True)
    wiersze_poz: list[list[str]] = []
    for k in sorted(lv):
        e = lv[k]
        sr = 100.0 * e["score"] / e["mozliwe"] if e["mozliwe"] else 0.0
        zal = sum(1 for r in answered if _level_of(r) == k and _s(r) >= 0.999)
        wiersze_poz.append([
            level_letter(k), level_name(k), f"{sr:.2f}%", str(e["n"]),
            f"{zal}/{e['n']}", f"{e['tok_out']:,}".replace(",", " "),
        ])
    # Ta sama tabela z szerokościami z danych — `tok wyj` też potrafi
    # przekroczyć zarezerwowane wcześniej 8 znaków.
    for linia in _tabela(["poz", "nazwa", "ocena", "zadań", "zaliczone", "tok wyj"],
                         wiersze_poz, lewe=(0, 1)):
        print(linia, flush=True)
    print("  " + "═" * 76, flush=True)


