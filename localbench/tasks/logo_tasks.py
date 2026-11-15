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
            # najpierw uruchamiamy kod tak, jak go napisał model (często sam wywołuje procedurę);
            # dopiero gdy nic nie narysował, dokładamy wywołanie z parametrem
            result = run_logo(src)
            if not result["segments"] or not result["ok"]:
                result = run_logo_proc(src, params["proc"], params.get("args", []))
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
            wrong = [round(v, 2) for v in lengths if abs(v - side) > 1e-6 * max(1.0, side)]
            if wrong:
                return 0.0, f"złe długości boków: {wrong[:4]} (oczekiwano {side:g})"
            if n >= 3:
                want_turn = params.get("turn", 360.0 / n)
                bad_turns = [round(t, 2) for t in _turns(result) if abs(t - want_turn) > 1e-3]
                if bad_turns:
                    return 0.0, f"złe kąty między bokami: {bad_turns[:4]} (oczekiwano {want_turn:.1f}°)"
            return 1.0, f"poprawnie: {n} odcinków po {side:g}, figura domknięta"

        if kind == "dashes":
            n = params["n"]
            length = params["length"]
            if len(segs) != n:
                return 0.0, f"narysowano {len(segs)} odcinków, oczekiwano {n}"
            bad = [round(v, 2) for v in lengths if abs(v - length) > 1e-6]
            if bad:
                return 0.0, f"złe długości kresek: {bad[:4]} (oczekiwano {length:g})"
            gaps = discontinuities(result)
            if gaps != n - 1:
                return 0.0, f"odcinki nie są rozdzielone: przerw {gaps}, oczekiwano {n - 1}"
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
         evaluator=logo_eval("dashes", n=4, length=10),
         solution="repeat 4 [ pu fd 50 pd fd 10 pu fd 40 rt 90 ]"),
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
         evaluator=kw([("fd", ["do przodu", "naprzód", "naprzod", "forward", "50"]),
                       ("rt", ["w prawo", "skręt w prawo", "skret w prawo", "right", "90"]),
                       ("pu", ["podnie", "podnosi", "nie rysuje", "penup", "pu bk", "pióro do góry", "pioro do gory"]),
                       ("pd", ["opu", "opuszcza", "rysuje", "pendown"])]),
         expect="`fd 50` — żółw idzie 50 kroków do przodu, `rt 90` — obrót w prawo o 90°, `pu` — pióro do góry "
                "(nie rysuje), `pd` — pióro w dół (rysuje)."),
]


# ------------------------------------------------------------------ evaluatory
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
    turn_ok = any(abs(v - 90) < 1e-9 for v in found)
    total_ok = any(abs(v - 360) < 1e-9 for v in found) or any(abs(v - 180) < 1e-9 for v in found)
    score = 0.34 * no + 0.33 * turn_ok + 0.33 * total_ok
    return round(score, 2), (f"nie={'ok' if no else 'NIE'} | kąt 90={'ok' if turn_ok else 'NIE'} | "
                             f"suma obrotu={'ok' if total_ok else 'NIE'}")


def _var_square(text: str) -> tuple[float, str]:
    src = _extract_logo(text)
    if not src.strip():
        return 0.0, "brak kodu Logo"
    if "make" not in src.lower():
        return 0.0, "brak użycia `make` (zmiennej)"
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
    return 1.0, "poprawnie: kwadrat o boku 60 z użyciem zmiennej"


def _tree(text: str) -> tuple[float, str]:
    """Drzewo rekurencyjne n=2: 14 odcinków (7 pni + 7 cofnięć), 4 liście."""
    src = _extract_logo(text)
    if not src.strip():
        return 0.0, "brak kodu Logo"
    if "to " not in src.lower() or ":n" not in src.lower():
        return 0.0, "brak procedury z parametrem :n"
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
    # punkt rozgałęzienia: co najmniej 3 końce odcinków w jednym punkcie
    points: dict[tuple[int, int], int] = {}
    for a, b in segs:
        for pt in (a, b):
            key = (round(pt[0], 6), round(pt[1], 6))
            points[key] = points.get(key, 0) + 1
    if max(points.values()) < 3:
        return 0.0, "brak punktu rozgałęzienia (oczekiwano węzła ze ≥3 odcinkami)"
    return 1.0, "poprawnie: 6 odcinków z rozgałęzieniami na dwóch poziomach"
