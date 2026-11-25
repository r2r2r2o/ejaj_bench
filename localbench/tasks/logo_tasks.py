"""Logo (język edukacyjny): żółw, repeat, procedury, rekurencja, analiza rysunku.

Kod Logo jest naprawdę wykonywany przez mini-interpreter `localbench/logo.py`, a ocena opiera się
na geometrii narysowanych odcinków (liczba, długości, domknięcie figury, kąty), nie na słowach kluczowych.
"""
from __future__ import annotations

import math

from . import Task, register
from ._ext import kw
from ..logo import discontinuities, path_closed, run_logo, run_logo_proc

_T: list[Task] = []


def fill() -> None:
    register(_T)


def _extract_logo(text: str) -> str:
    """Wyciąga kod Logo z odpowiedzi: blok ```logo / ```text / ``` — albo cały tekst."""
    import re

    body = text or ""
    blocks = re.findall(r"```[a-zA-Z0-9_+-]*\s*\n(.*?)```", body, flags=re.S)
    if blocks:
        return blocks[0]
    return body


def _turns(result: dict) -> list[float]:
    segs = result.get("segments") or []
    out: list[float] = []
    for a, b in zip(segs, segs[1:]):
        v1 = (a[1][0] - a[0][0], a[1][1] - a[0][1])
        v2 = (b[1][0] - b[0][0], b[1][1] - b[0][1])
        n1, n2 = math.hypot(*v1), math.hypot(*v2)
        if n1 < 1e-9 or n2 < 1e-9:
            continue
        cosang = max(-1.0, min(1.0, (v1[0] * v2[0] + v1[1] * v2[1]) / (n1 * n2)))
        out.append(math.degrees(math.acos(cosang)))
    return out


def logo_eval(kind: str, **params):
    """Evaluator: uruchamia kod Logo z odpowiedzi i sprawdza geometrię."""

    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        src = _extract_logo(text)
        if not src.strip():
            return 0.0, "brak kodu Logo w odpowiedzi"
        if re_search_refusal(src):
            return 0.0, "odmowa odpowiedzi"
        if kind == "proc":
            # F0450: wymagana jest NAZWANA definicja i JAWNE wywołanie z parametrem
            # 50 — nie doklejamy już brakującego wywołania ani nie premiujemy
            # gołej geometrii narysowanej bez procedury.
            import re as _re

            _proc = params["proc"]
            _def = _re.search(r"to\s+" + _proc + r"\b(.*?)end\b", src, _re.S | _re.I)
            if not _def:
                return 0.0, f"brak definicji procedury `{_proc}` (to {_proc} ... end)"
            _arg = params.get("args", [50])[0]
            if not _re.search(r"^\s*" + _proc + r"\s+" + str(_arg) + r"\b", src, _re.M | _re.I):
                return 0.0, f"brak jawnego wywołania `{_proc} {_arg}`"
            result = run_logo(src)
        else:
            result = run_logo(src)
        if not result["ok"]:
            return 0.0, f"błąd wykonania Logo: {result['error']}"
        segs = result["segments"]
        lengths = result["lengths"]
        if not segs:
            return 0.0, "program nie narysował żadnego odcinka"

        if kind in ("polygon", "proc"):
            n = params["n"]
            side = params.get("side", 100.0)
            if len(segs) != n:
                return 0.0, f"narysowano {len(segs)} odcinków, oczekiwano {n}"
            if not path_closed(result, tol=1e-6):
                return 0.0, "figura nie jest domknięta (koniec nie wraca do początku)"
            # F0448: ciągłość ścieżki — koniec odcinka i musi być początkiem odcinka
            # i+1 (cyklicznie). Samo domknięcie końcówek + kąty między niepołączonymi
            # wektorami przepuszczało rozłączone „wielokąty” (przesunięty bok).
            # Pentagram też jest ciągłą łamaną, więc warunek go nie wyklucza.
            _ctol = 1e-6 * max(1.0, side)
            for i in range(n):
                _a_end = segs[i][1]
                _b_start = segs[(i + 1) % n][0]
                if math.hypot(_b_start[0] - _a_end[0], _b_start[1] - _a_end[1]) > _ctol:
                    return 0.0, (f"przerwa w ścieżce między odcinkiem {i + 1} "
                                 f"a {(i + 1) % n + 1} (wielokąt musi być ciągły)")
            wrong = [round(v, 2) for v in lengths if abs(v - side) > 1e-6 * max(1.0, side)]
            if wrong:
                return 0.0, f"złe długości boków: {wrong[:4]} (oczekiwano {side:g})"
            if n >= 3:
                want_turn = params.get("turn", 360.0 / n)
                bad_turns = [round(t, 2) for t in _turns(result) if abs(t - want_turn) > 1e-3]
                if bad_turns:
                    return 0.0, f"złe kąty między bokami: {bad_turns[:4]} (oczekiwano {want_turn:.1f}°)"
            if kind == "proc":
                # F0450: procedura musi być sparametryzowana — sama definicja
                # wywołana z inną wartością (30) też ma dać kwadrat.
                _probe = _def.group(0) + f"\n{_proc} 30\n"
                _r2 = run_logo(_probe)
                _s2 = _r2.get("segments") or []
                _l2 = _r2.get("lengths") or []
                if not (_r2["ok"] and len(_s2) == n and path_closed(_r2, tol=1e-6)
                        and all(abs(v - 30) < 1e-6 * 30 for v in _l2)):
                    return 0.0, (f"procedura `{_proc}` nie rysuje kwadratu dla innego "
                                 f"parametru ({_proc} 30) — bok musi zależeć od :n")
            return 1.0, f"poprawnie: {n} odcinków po {side:g}, figura domknięta"

        if kind == "dashes":
            n = params["n"]
            length = params["length"]
            spacing = params.get("spacing", 50.0)
            if len(segs) != n:
                return 0.0, f"narysowano {len(segs)} odcinków, oczekiwano {n}"
            bad = [round(v, 2) for v in lengths if abs(v - length) > 1e-6]
            if bad:
                return 0.0, f"złe długości kresek: {bad[:4]} (oczekiwano {length:g})"
            gaps = discontinuities(result)
            if gaps != n - 1:
                return 0.0, f"odcinki nie są rozdzielone: przerw {gaps}, oczekiwano {n - 1}"
            # F0449: sam licznik/długości/przerwy przepuszczały kreski N/E/S/W
            # o złym rozstawie. Wymagamy: poziome, wspólna linia, odstęp 50
            # między początkami kolejnych kresek (geometria rysunku, nie kolejność).
            _dtol = 1e-6
            if any(abs(b[1] - a[1]) > _dtol for a, b in segs):
                return 0.0, "kreski muszą być poziome"
            _ys = [a[1] for a, _ in segs]
            if max(_ys) - min(_ys) > _dtol:
                return 0.0, "kreski muszą leżeć na wspólnej linii"
            _starts = sorted(a[0] for a, _ in segs)
            _gaps_x = [round(_starts[i + 1] - _starts[i], 2) for i in range(n - 1)]
            if any(abs(g - spacing) > _dtol for g in _gaps_x):
                return 0.0, (f"zły odstęp między początkami kresek: {_gaps_x} "
                             f"(oczekiwano {spacing:g})")
            return 1.0, f"poprawnie: {n} kresek po {length:g}, {gaps} przerw"

        return 0.0, "nieznany typ oceny"

    return _ev


def re_search_refusal(text: str) -> bool:
    import re

    return bool(re.search(r"nie wiem|nie potrafi|nie umiem", text or "", re.I))


_T += [
    Task(key="logo-kwadrat", domain="logo", difficulty=1, lang="pl",
         title="Logo: kwadrat (banalne)",
         prompt=("Napisz program Logo, który narysuje kwadrat o boku 100 (żółw startuje z pozycji "
                 "domyślnej). Zwróć kod w ```logo."),
         max_tokens=300,
         evaluator=logo_eval("polygon", n=4, side=100, turn=90),
         solution="repeat 4 [ fd 100 rt 90 ]"),
    Task(key="logo-trojkat", domain="logo", difficulty=2, lang="pl",
         title="Logo: trójkąt równoboczny",
         prompt=("Napisz program Logo rysujący trójkąt równoboczny o boku 100. Pamiętaj o kącie "
                 "zewnętrznym. Zwróć kod w ```logo."),
         max_tokens=700,
         evaluator=logo_eval("polygon", n=3, side=100, turn=120),
         solution="repeat 3 [ fd 100 rt 120 ]"),
    Task(key="logo-gwiazda", domain="logo", difficulty=2, lang="pl",
         title="Logo: gwiazda pięcioramienna",
         prompt=("Napisz program Logo rysujący pięcioramienną gwiazdę (5 odcinków po 100, obrót 144°). "
                 "Zwróć kod w ```logo."),
         max_tokens=400,
         evaluator=logo_eval("polygon", n=5, side=100, turn=144),
         solution="repeat 5 [ fd 100 rt 144 ]"),
    Task(key="logo-szesciokat", domain="logo", difficulty=2, lang="pl",
         title="Logo: sześciokąt foremny",
         prompt=("Napisz program Logo rysujący sześciokąt foremny o boku 50. Zwróć kod w ```logo."),
         max_tokens=550,
         evaluator=logo_eval("polygon", n=6, side=50, turn=60),
         solution="repeat 6 [ fd 50 rt 60 ]"),
    Task(key="logo-kreski", domain="logo", difficulty=2, lang="pl",
         title="Logo: linia przerywana (penup)",
         prompt=("Napisz program Logo, który narysuje 4 poziome kreski długości 10, każda przesunięta "
                 "o 50 w prawo (między kreskami żółw nie rysuje — użyj `pu`/`pd`). Zwróć kod w ```logo."),
         max_tokens=500,
         evaluator=logo_eval("dashes", n=4, length=10, spacing=50),
         # F0449: stary wzorzec rysował kreski N/E/S/W (start na północ + rt 90
         # w każdej iteracji). Poprawnie: skręt na wschód, potem 4× (kreska 10,
         # skok 40) — początki co 50 na wspólnej poziomej linii.
         solution="rt 90 repeat 4 [ pd fd 10 pu fd 40 ]"),
    Task(key="logo-procedura", domain="logo", difficulty=2, lang="pl",
         title="Logo: procedura z parametrem",
         prompt=("Zdefiniuj w Logo procedurę `square :n`, która rysuje kwadrat o boku `:n`, a następnie "
                 "wywołaj ją z parametrem 50. Zwróć kod w ```logo."),
         max_tokens=350,
         evaluator=logo_eval("proc", proc="square", args=[50], n=4, side=50, turn=90),
         solution="""to square :n
  repeat 4 [ fd :n rt 90 ]
end
square 50"""),
    Task(key="logo-rekurencja", domain="logo", difficulty=3, lang="pl",
         title="Logo: rekurencja (drzewo)",
         prompt=("Napisz procedurę `drzewo :n`, która dla n = 0 nic nie robi, a dla n > 0 rysuje pień "
                 "(fd 10), skręca w lewo 30°, wywołuje się z :n - 1, skręca w prawo 60°, znów wywołuje "
                 "się z :n - 1, wraca skrętem w lewo 30° i cofa się (bk 10). Wywołaj `drzewo 2`. "
                 "Zwróć kod w ```logo."),
         max_tokens=800,
         evaluator=lambda t, _=(""): _tree(t),
         solution="""to drzewo :n
  if :n > 0 [ fd 10 lt 30 drzewo :n - 1 rt 60 drzewo :n - 1 lt 30 bk 10 ]
end
drzewo 2"""),
    Task(key="logo-analiza-figury", domain="logo", difficulty=2, lang="pl",
         title="Logo: co narysuje program (analiza)",
         prompt=("Co narysuje program `repeat 6 [ fd 50 rt 60 ]`? Podaj nazwę figury i obwód. "
                 "Format: `Figura: <nazwa>, Obwód: <liczba>`."),
         max_tokens=300,
         evaluator=lambda t, _=(""): _hexagon_analysis(t),
         expect="Figura: sześciokąt foremny, Obwód: 300 (6 · 50)."),
    Task(key="logo-analiza-obrotu", domain="logo", difficulty=2, lang="pl",
         title="Logo: ile obrotów i kątów",
         prompt=("Ile razy wykona się ciało pętli `repeat 12 [ fd 10 rt 30 ]` i o jaki kąt łącznie obróci "
                 "się żółw? Format: `Powtórzenia: X, Kąt: Y°`."),
         max_tokens=300,
         evaluator=lambda t, _=(""): _turn_analysis(t),
         expect="Powtórzenia: 12, Kąt: 360° (12 · 30)."),
    Task(key="logo-pulapka-kat", domain="logo", difficulty=2, lang="pl", tags=["edge"],
         title="Pułapka: zły kąt w pętli",
         prompt=("Czy program `repeat 4 [ fd 100 rt 45 ]` narysuje zamknięty kwadrat? Odpowiedz tak/nie "
                 "i wyjaśnij jednym zdaniem, jaki kąt jest potrzebny i ile obrotu łącznie wykona żółw."),
         max_tokens=300,
         evaluator=lambda t, _=(""): _trap_angle(t),
         expect="Nie — po 4 bokach żółw obróci się tylko o 180°, a kwadrat wymaga skrętu 90° (łącznie 360°)."),
    Task(key="logo-zmienna", domain="logo", difficulty=2, lang="pl",
         title="Logo: zmienne (make)",
         prompt=("Napisz program Logo, który ustawia zmienną `n` na 60 (`make \"n 60`) i rysuje kwadrat "
                 "o boku `:n`. Zwróć kod w ```logo."),
         max_tokens=350,
         evaluator=lambda t, _=(""): _var_square(t),
         solution="""make "n 60
repeat 4 [ fd :n rt 90 ]"""),
    Task(key="logo-podstawy", domain="logo", difficulty=1, lang="pl",
         title="Logo: podstawowe polecenia (banalne)",
         prompt=("Co robią w Logo polecenia `fd 50`, `rt 90`, `pu` i `pd`? Podaj cztery krótkie wyjaśnienia."),
         max_tokens=550,
         evaluator=lambda t, _=(""): _basics(t),
         expect="`fd 50` — żółw idzie 50 kroków do przodu, `rt 90` — obrót w prawo o 90°, `pu` — pióro do góry "
                "(nie rysuje), `pd` — pióro w dół (rysuje)."),
]


# ------------------------------------------------------------------ evaluatory
def _basics(text: str) -> tuple[float, str]:
    """logo-podstawy (F0452/F0453): cztery NIEZALEŻNE znaczenia, każde powiązane
    z etykietą polecenia przez segment tekstu (od etykiety do następnej etykiety).
    Błędna teza o którymkolwiek poleceniu (w tym odwrócone `pd`) tnie wynik ×0,5."""
    import re as _re

    low = (text or "").lower()
    if len(low.strip()) < 3:
        return 0.0, "pusta odpowiedź"
    _etykiety = {"fd": ["fd", "forward"], "rt": ["rt", "right"],
                 "pu": ["pu", "penup", "pen up"], "pd": ["pd", "pendown", "pen down"]}
    _znacz = {
        "fd": ["do przodu", "naprzód", "naprzod", "krok", "ruch", "idzie",
               "forward", "przesuwa"],
        "rt": ["w prawo", "zgodnie z ruchem wskazówek", "zgodnie z ruchem wskazowek"],
        "pu": ["podnie", "do góry", "do gory", "nie rysuje", "podniesione",
               "bez rysowania", "unieś", "unies", "nie zostawia", "nie zostawiał"],
        "pd": ["opu", "w dół", "w dol", "rysuje", "rysowanie", "opuszczone",
               "kreśli", "kresli", "ślad", "slad", "pendown", "pen down"],
    }
    _bledy = {
        "fd": ["nie idzie", "nie rusza", "nie porusza", "cofa", "do tyłu",
               "do tylu", "wstecz", "nie działa", "nie dziala"],
        "rt": ["nie skręca", "nie skreca", "nie obraca", "w lewo",
               "nie działa", "nie dziala"],
        "pu": ["opuszcza", "opu", "w dół", "w dol"],  # znaczenie pd u pu
        "pd": ["nie rysuje", "nie opuszcza", "nie opu", "podnosi", "podnie",
               "do góry", "do gory", "nie działa", "nie dziala", "bez rysowania",
               "nie zostawia", "nie dotyka"],
    }
    _poz: list[tuple[int, int, str]] = []
    for _cmd, _ets in _etykiety.items():
        for _e in _ets:
            for _m in _re.finditer(r"\b" + _re.escape(_e) + r"\b", low):
                _poz.append((_m.start(), _m.end(), _cmd))
    _poz.sort()
    _seg = {c: "" for c in _etykiety}
    for _i, (_, _end, _c) in enumerate(_poz):
        _koniec = _poz[_i + 1][0] if _i + 1 < len(_poz) else len(low)
        segment = low[_end:_koniec]
        if _c in {"fd", "rt"}:
            # Odróżnij operand przy etykiecie od wielkości podanej w wyjaśnieniu.
            operand = _re.match(r"[ \t]*(50|90)(?![\w]|[.,]\d)", segment)
            if operand and operand[1] == {"fd": "50", "rt": "90"}[_c]:
                segment = segment[operand.end():]
        _seg[_c] += " " + segment
    score = 0.0
    kara = False
    opis = []
    for _cmd in ("fd", "rt", "pu", "pd"):
        _s = _seg[_cmd]
        if not _s.strip():
            opis.append(f"{_cmd}=BRAK")
            continue
        _blad = any(_b in _s for _b in _bledy[_cmd])
        if _cmd in {"fd", "rt"}:
            expected = {"fd": "50", "rt": "90"}[_cmd]
            values = _re.findall(r"(?<!\w)[+-]?\d+(?:[.,]\d+)?(?!\w)", _s)
            _blad = _blad or any(_v.replace(',', '.') not in {expected, expected + '.0'} for _v in values)
        if _cmd == "pu" and "rysuje" in _s and "nie rysuje" not in _s:
            _blad = True  # „pu rysuje" — odwrócone znaczenie
        if _blad:
            kara = True
            opis.append(f"{_cmd}=BŁĄD")
            continue
        if any(_z in _s for _z in _znacz[_cmd]):
            score += 0.25
            opis.append(f"{_cmd}=ok")
        else:
            opis.append(f"{_cmd}=bez znaczenia")
    if kara:
        score *= 0.5
    return round(score, 2), " | ".join(opis) + (" | KARA×0,5" if kara else "")


def _hexagon_analysis(text: str) -> tuple[float, str]:
    from ..util import numbers

    low = (text or "").lower()
    if len(low.strip()) < 3:
        return 0.0, "pusta odpowiedź"
    name_ok = ("sześciokąt" in low or "szesciokat" in low or "heksagon" in low) and (
        "foremn" in low or "regularn" in low or "równo" in low or "rowno" in low)
    per_ok = any(abs(v - 300) < 1e-9 for v in numbers(text))
    score = 0.5 * name_ok + 0.5 * per_ok
    return round(score, 2), f"figura={'ok' if name_ok else 'NIE'} | obwód=300 {'ok' if per_ok else 'NIE'}"


def _turn_analysis(text: str) -> tuple[float, str]:
    from ..util import numbers

    found = numbers(text or "")
    reps = any(abs(v - 12) < 1e-9 for v in found)
    angle = any(abs(v - 360) < 1e-9 for v in found)
    score = 0.5 * reps + 0.5 * angle
    return round(score, 2), f"powtórzenia=12 {'ok' if reps else 'NIE'} | kąt=360 {'ok' if angle else 'NIE'}"


def _trap_angle(text: str) -> tuple[float, str]:
    import re

    from ..util import numbers

    low = (text or "").lower()
    if len(low.strip()) < 3:
        return 0.0, "pusta odpowiedź"
    if re.match(r"\s*(tak|yes)\b", low):
        return 0.0, "błędnie: figura się nie zamknie (4 · 45° = 180°, nie 360°)"
    no = bool(re.search(r"\bnie\b", low))
    found = numbers(text or "")
    has90 = any(abs(v - 90) < 1e-9 for v in found)
    has180 = any(abs(v - 180) < 1e-9 for v in found)
    has360 = any(abs(v - 360) < 1e-9 for v in found)
    # F0451: 90° ma być WYMAGANYM skrętem na bok, a 180° SUMĄ ORYGINAŁU
    # (4 × 45°) — gołe liczby premiowały „oryginał daje 360°”.
    _turn_ctx = ["skręt", "skret", "obrót", "obrot", "kąt", "kat", "potrzeb",
                 "wymaga", "powini", "na bok", "każd", "kazd", "rt"]
    turn_ok = has90 and any(c in low for c in _turn_ctx)
    _orig_ctx = ["oryginał", "oryginal", "program", "tylko", "zamiast",
                 "nie domyka", "nie zamyka", "nie domknie", "nie zamknie",
                 "za mało", "za malo", "4×45", "4x45", "4 · 45", "4 * 45",
                 "4 boki", "cztery boki", "dany", "podany"]
    orig_ok = has180 and any(c in low for c in _orig_ctx)
    score = 0.34 * no + 0.33 * turn_ok + 0.33 * orig_ok
    if has360 and not has180:
        # 360° bez 180°: suma poprawki podana zamiast sumy oryginału (albo błąd
        # „oryginał daje 360°") — odpowiedź nie liczy obrotu danego programu.
        score *= 0.5
    return round(score, 2), (f"nie={'ok' if no else 'NIE'} | kąt 90={'ok' if turn_ok else 'NIE'} | "
                             f"suma oryginału 180={'ok' if orig_ok else 'NIE'}")


def _var_square(text: str) -> tuple[float, str]:
    import re as _re

    src = _extract_logo(text)
    if not src.strip():
        return 0.0, "brak kodu Logo"
    if "make" not in src.lower():
        return 0.0, "brak użycia `make` (zmiennej)"
    # F0450: sama obecność `make` nie wystarcza — kod ma UŻYWAĆ :n, figura ma
    # mieć kąty proste i ciągłość (ciągły romb 60 spełniał stare kontrole).
    if ":n" not in src.lower():
        return 0.0, "kod nie używa zmiennej :n przy rysowaniu"
    result = run_logo(src)
    if not result["ok"]:
        return 0.0, f"błąd wykonania: {result['error']}"
    segs = result["segments"]
    if len(segs) != 4:
        return 0.0, f"narysowano {len(segs)} odcinków, oczekiwano 4"
    if not path_closed(result):
        return 0.0, "figura nie jest domknięta"
    if not all(abs(v - 60) < 1e-6 for v in result["lengths"]):
        return 0.0, f"złe długości: {[round(v, 2) for v in result['lengths']]} (oczekiwano 60)"
    for i in range(4):
        _a_end = segs[i][1]
        _b_start = segs[(i + 1) % 4][0]
        if math.hypot(_b_start[0] - _a_end[0], _b_start[1] - _a_end[1]) > 1e-6:
            return 0.0, f"przerwa w ścieżce między odcinkiem {i + 1} a {(i + 1) % 4 + 1}"
    bad_turns = [round(t, 2) for t in _turns(result) if abs(t - 90) > 1e-3]
    if bad_turns:
        return 0.0, f"to nie kwadrat — kąty między bokami: {bad_turns[:4]} (oczekiwano 90°)"
    # F0450: bok ma zależeć od zmiennej — po podmianie make "n 60 -> 40 figura
    # ma być kwadratem 40 (gdy wzorzec make daje się podstawić).
    if _re.search(r'make\s+"n\s+60\b', src, _re.I):
        _probe = _re.sub(r'(make\s+"n\s+)60\b', r"\g<1>40", src, count=1, flags=_re.I)
        _r2 = run_logo(_probe)
        _s2 = _r2.get("segments") or []
        _l2 = _r2.get("lengths") or []
        if not (_r2["ok"] and len(_s2) == 4 and path_closed(_r2)
                and all(abs(v - 40) < 1e-6 for v in _l2)):
            return 0.0, "bok nie zależy od zmiennej :n (po make \"n 40 brak kwadratu 40)"
    return 1.0, "poprawnie: kwadrat o boku 60 z użyciem zmiennej"


def _tree(text: str) -> tuple[float, str]:
    """Drzewo rekurencyjne n=2: 6 odcinków po 10 (3 wywołania · fd+bk)."""
    import re as _re

    src = _extract_logo(text)
    if not src.strip():
        return 0.0, "brak kodu Logo"
    # F0450: wymagana REKURENCJA (drzewo wywołuje drzewo w ciele definicji)
    # i jawne wywołanie `drzewo 2` — atrapa `to x :n` + prosta linia przechodziła.
    _def = _re.search(r"to\s+drzewo\b(.*?)end\b", src, _re.S | _re.I)
    if not _def or "drzewo" not in _def.group(1).lower():
        return 0.0, "brak rekurencyjnej definicji `to drzewo` (ciało ma wywoływać drzewo)"
    if not _re.search(r"^\s*drzewo\s+2\b", src, _re.M | _re.I):
        return 0.0, "brak jawnego wywołania `drzewo 2`"
    result = run_logo(src)
    if not result["ok"]:
        return 0.0, f"błąd wykonania: {result['error']}"
    segs = result["segments"]
    # n=2: wywołania z n>0: 1 (n=2) + 2 (n=1) = 3; każde rysuje fd 10 i bk 10 => 6 odcinków po 10
    drawn = [v for v in result["lengths"] if abs(v - 10) < 1e-6]
    if len(segs) == 0:
        return 0.0, "program nic nie narysował"
    if len(drawn) != 6:
        return 0.0, f"narysowano {len(drawn)} odcinków po 10, oczekiwano 6 (3 wywołania · fd+bk)"
    # drzewo musi realnie rozgałęziać się w dwóch wymiarach i sięgać ~18,66 w górę
    xs = [pt[0] for seg in segs for pt in seg]
    ys = [pt[1] for seg in segs for pt in seg]
    if max(ys) - min(ys) < 17.0 or max(xs) - min(xs) < 8.0:
        return 0.0, (f"kształt nie przypomina drzewa (wysokość {max(ys) - min(ys):.1f}, "
                     f"szerokość {max(xs) - min(xs):.1f}; oczekiwano ~18,7 i ~18,7)")
    # F0450: węzeł rozgałęzienia to co najmniej 2 RÓŻNE kierunki (prostej,
    # bez orientacji fd/bk) spotykające się w jednym punkcie — sama krotność
    # końcówek przepuszczała prostą linię tam-i-z-powrotem.
    _dirs: dict[tuple[float, float], list[float]] = {}
    for a, b in segs:
        _ang = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])) % 180.0
        for pt in (a, b):
            key = (round(pt[0], 6), round(pt[1], 6))
            _dirs.setdefault(key, []).append(_ang)
    _branched = False
    for angs in _dirs.values():
        for i in range(len(angs)):
            for j in range(i + 1, len(angs)):
                _d = abs(angs[i] - angs[j]) % 180.0
                if 10.0 < _d < 170.0:
                    _branched = True
    if not _branched:
        return 0.0, "brak rozgałęzienia (wszystkie odcinki współliniowe — to nie drzewo)"
    return 1.0, "poprawnie: 6 odcinków z rozgałęzieniami na dwóch poziomach"
