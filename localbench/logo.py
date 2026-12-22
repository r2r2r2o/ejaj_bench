"""Mini-interpreter Logo: żółw, `repeat`, procedury z parametrami, proste wyrażenia.

Po co: zadania z Logo mają być oceniane *realnie* — uruchamiamy kod i sprawdzamy, co narysował
żółw (długości odcinków, domknięcie figury, liczbę „skoków” po `penup`), a nie czy w tekście
pojawiło się słowo „repeat”.

Obsługiwany podzbiór Logo:
    forward/fd, back/bk, right/rt, left/lt, penup/pu, pendown/pd, home, clearscreen/cs,
    setheading/seth (0 = w górę, zgodnie z zegarem), setx, sety, setxy,
    repeat n [ ... ], to nazwa :a :b ... end, wywołania procedur,
    print/show (ignorowane), make "x wartość, if warunek [ ... ] (warunki < > =),
    wyrażenia: liczby, :zmienne, + - * / (łącznie od lewej).
"""
from __future__ import annotations

import math
import re

MAX_STEPS = 20000
MAX_DEPTH = 200

_TOKEN_RE = re.compile(r"""
    \[|\]|
    -?\d+(?:\.\d+)?|          # liczby (także -10)
    :[A-Za-z_][A-Za-z0-9_]*|  # :zmienna
    "[A-Za-z_][A-Za-z0-9_]*|  # "słowo
    [A-Za-z_][A-Za-z0-9_]*|   # nazwa polecenia
    [+\-*/]|
    [<>=]
""", re.X)

_COMMENT_RE = re.compile(r";[^\n]*")


class LogoError(Exception):
    pass


def tokenize(source: str) -> list[str]:
    src = _COMMENT_RE.sub("", source or "")
    return _TOKEN_RE.findall(src)


class Turtle:
    def __init__(self) -> None:
        self.x = 0.0
        self.y = 0.0
        self.heading = 90.0  # klasyczne Logo: żółw startuje zwrócony "do góry" (północ)
        self.pen = True
        self.segments: list[tuple[tuple[float, float], tuple[float, float]]] = []

    def move(self, dist: float) -> None:
        rad = math.radians(self.heading)
        nx = self.x + dist * math.cos(rad)
        ny = self.y + dist * math.sin(rad)
        if self.pen:
            self.segments.append(((self.x, self.y), (nx, ny)))
        self.x, self.y = nx, ny

    def go_to(self, x: float, y: float) -> None:
        if self.pen:
            self.segments.append(((self.x, self.y), (x, y)))
        self.x, self.y = x, y

    def turn(self, angle: float) -> None:
        # w Logo `right` obraca zgodnie z ruchem wskazówek zegara
        self.heading = (self.heading - angle) % 360.0


class Interpreter:
    def __init__(self, source: str) -> None:
        self.tokens = tokenize(source)
        self.pos = 0
        self.turtle = Turtle()
        self.procs: dict[str, tuple[list[str], list]] = {}
        self.steps = 0

    # ---------------------------------------------------------------- tokeny
    def peek(self) -> str | None:
        return self.tokens[self.pos] if self.pos < len(self.tokens) else None

    def next(self) -> str:
        tok = self.peek()
        if tok is None:
            raise LogoError("nieoczekiwany koniec programu")
        self.pos += 1
        return tok

    # ------------------------------------------------------------------ main
    def run(self) -> Turtle:
        self._exec_block(stop=None, env={}, depth=0)
        return self.turtle

    # -------------------------------------------------------------- wyrażenia
    def _atom(self, env: dict[str, float]) -> float | str:
        tok = self.next()
        if re.fullmatch(r"-?\d+(?:\.\d+)?", tok):
            return float(tok)
        if tok.startswith(":"):
            name = tok[1:].lower()
            if name not in env:
                raise LogoError(f"nieznana zmienna {tok}")
            return env[name]
        if tok.startswith('"'):
            return tok[1:]
        if tok in ("sum", "product", "difference", "quotient", "sqrt"):
            a = self._value(env)
            b = self._value(env) if tok != "sqrt" else None
            a = float(a)  # type: ignore[arg-type]
            if tok == "sum":
                return a + float(b)  # type: ignore[arg-type]
            if tok == "product":
                return a * float(b)  # type: ignore[arg-type]
            if tok == "difference":
                return a - float(b)  # type: ignore[arg-type]
            if tok == "quotient":
                if float(b) == 0:  # type: ignore[arg-type]
                    raise LogoError("dzielenie przez zero")
                return a / float(b)  # type: ignore[arg-type]
            if a < 0:
                raise LogoError("sqrt z liczby ujemnej")
            return math.sqrt(a)
        raise LogoError(f"nieoczekiwany token {tok!r} (oczekiwano wartości)")

    def _value(self, env: dict[str, float]) -> float:
        result = self._atom(env)
        while self.peek() in ("+", "-", "*", "/"):
            op = self.next()
            rhs = self._atom(env)
            a, b = float(result), float(rhs)  # type: ignore[arg-type]
            if op == "+":
                result = a + b
            elif op == "-":
                result = a - b
            elif op == "*":
                result = a * b
            else:
                if b == 0:
                    raise LogoError("dzielenie przez zero")
                result = a / b
        if isinstance(result, str):
            raise LogoError("oczekiwano liczby, otrzymano słowo")
        return float(result)

    # ---------------------------------------------------------------- bloki
    def _collect_block(self) -> list[str]:
        if self.peek() != "[":
            raise LogoError("oczekiwano '['")
        self.next()
        depth = 1
        out: list[str] = []
        while True:
            tok = self.next()
            if tok == "[":
                depth += 1
            elif tok == "]":
                depth -= 1
                if depth == 0:
                    return out
            out.append(tok)

    def _exec_block(self, stop: str | None, env: dict[str, float], depth: int) -> None:
        if depth > MAX_DEPTH:
            raise LogoError("przekroczono limit rekurencji")
        while True:
            tok = self.peek()
            if tok is None:
                if stop:
                    raise LogoError(f"brak '{stop}'")
                return
            if stop and tok == stop:
                self.next()
                return
            self._statement(env, depth)

    def _statement(self, env: dict[str, float], depth: int) -> None:
        self.steps += 1
        if self.steps > MAX_STEPS:
            raise LogoError("zbyt wiele kroków")
        tok = self.next()
        low = tok.lower()

        if low in ("fd", "forward"):
            self.turtle.move(self._value(env))
            return
        if low in ("bk", "back"):
            self.turtle.move(-self._value(env))
            return
        if low in ("rt", "right"):
            self.turtle.turn(self._value(env))
            return
        if low in ("lt", "left"):
            self.turtle.turn(-self._value(env))
            return
        if low in ("seth", "setheading"):
            self.turtle.heading = (90.0 - self._value(env)) % 360.0
            return
        if low == "setxy":
            x = self._value(env)
            self.turtle.go_to(x, self._value(env))
            return
        if low == "setx":
            self.turtle.go_to(self._value(env), self.turtle.y)
            return
        if low == "sety":
            self.turtle.go_to(self.turtle.x, self._value(env))
            return
        if low in ("pu", "penup"):
            self.turtle.pen = False
            return
        if low in ("pd", "pendown"):
            self.turtle.pen = True
            return
        if low == "home":
            self.turtle.x = self.turtle.y = 0.0
            self.turtle.heading = 90.0
            return
        if low in ("cs", "clearscreen", "clean"):
            self.turtle.segments.clear()
            return
        if low == "repeat":
            times = self._value(env)
            block = self._collect_block()
            count = int(times)  # zachowaj dotychczasową konwersję i jej błędy
            if not block:
                # Puste ciało nie zużywa kroków _statement; bez tej ścieżki
                # dowolnie wiele iteracji omija MAX_STEPS. Zachowaj kontrolę
                # głębokości, którą pierwsze wejście do bloku by wykonało.
                if count > 0 and depth + 1 > MAX_DEPTH:
                    raise LogoError("przekroczono limit rekurencji")
                return
            for _ in range(count):
                self._run_tokens(block, env, depth + 1)
            return
        if low in ("print", "show"):
            if self.peek() == "[":
                self._collect_block()
            else:
                self._value(env)
            return
        if low == "make":
            name = self.next()
            if not name.startswith('"'):
                raise LogoError('make wymaga "nazwy')
            # zmienna może przechowywać liczbę ALBO słowo (np. make "color "blue)
            if self.peek() and self.peek().startswith('"'):
                env[name[1:].lower()] = self.next()[1:]  # type: ignore[assignment]
            else:
                env[name[1:].lower()] = self._value(env)
            return
        if low == "if":
            cond = self._condition(env)
            block = self._collect_block()
            if cond:
                self._run_tokens(block, env, depth + 1)
            return
        if low == "to":
            self._define(depth)
            return
        if low == "end":
            return

        # wywołanie procedury użytkownika
        name = low
        if name not in self.procs:
            raise LogoError(f"nieznane polecenie {tok!r}")
        params, body = self.procs[name]
        call_env: dict[str, float] = {}
        for param in params:
            call_env[param] = self._value(env)
        self._run_tokens(body, call_env, depth + 1)

    def _condition(self, env: dict[str, float]) -> bool:
        left = self._value(env)
        op = self.next()
        right = self._value(env)
        if op == "<":
            return left < right
        if op == ">":
            return left > right
        if op == "=":
            return abs(left - right) < 1e-12
        raise LogoError(f"nieznany operator porównania {op!r}")

    def _define(self, depth: int) -> None:
        name = self.next().lower()
        params: list[str] = []
        while self.peek() and self.peek().startswith(":"):
            params.append(self.next()[1:].lower())
        body: list[str] = []
        nest = 0
        while True:
            tok = self.next()
            if tok.lower() == "to":
                nest += 1
            if tok.lower() == "end":
                if nest == 0:
                    break
                nest -= 1
            body.append(tok)
        self.procs[name] = (params, body)

    def _run_tokens(self, tokens: list[str], env: dict[str, float], depth: int) -> None:
        """Wykonuje listę tokenów w bloku (nowy kontekst pozycji, wspólny żółw i procedury)."""
        saved = (self.tokens, self.pos)
        self.tokens, self.pos = tokens, 0
        try:
            self._exec_block(stop=None, env=env, depth=depth)
        finally:
            self.tokens, self.pos = saved


def run_logo(source: str) -> dict:
    """Uruchamia program Logo, zwracając ok/error i geometrię albo wyjątek.

    Łapie tylko LogoError. Nie gwarantuje braku wyjątków ani tego, że ok=True
    oznacza skończone współrzędne: nie gwarantuje skończoności geometrii.
    """
    try:
        turtle = Interpreter(source).run()
    except LogoError as exc:
        return {"ok": False, "error": str(exc), "segments": [], "lengths": [],
                "final": (0.0, 0.0, 0.0)}
    lengths = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in turtle.segments]
    return {"ok": True, "error": "", "segments": turtle.segments, "lengths": lengths,
            "final": (turtle.x, turtle.y, turtle.heading % 360.0)}


def run_logo_proc(source: str, proc: str, args: list[float]) -> dict:
    """Definiuje procedury z `source` i wywołuje `proc` z argumentami."""
    call = " ".join([proc] + [f"{a:g}" for a in args])
    return run_logo(f"{source}\n{call}")


# ------------------------------------------------------------------ geometria
def _dist(p: tuple[float, float], q: tuple[float, float]) -> float:
    return math.hypot(p[0] - q[0], p[1] - q[1])


def path_closed(result: dict, tol: float = 1e-6) -> bool:
    segs = result.get("segments") or []
    if not segs:
        return False
    return _dist(segs[0][0], segs[-1][1]) <= tol


def discontinuities(result: dict, tol: float = 1e-6) -> int:
    segs = result.get("segments") or []
    return sum(1 for a, b in zip(segs, segs[1:]) if _dist(a[1], b[0]) > tol)


def total_turning(result: dict, tol: float = 1e-6) -> float:
    """Suma wartości bezwzględnych kątów między kolejnymi odcinkami (w stopniach)."""
    segs = result.get("segments") or []
    total = 0.0
    for a, b in zip(segs, segs[1:]):
        v1 = (a[1][0] - a[0][0], a[1][1] - a[0][1])
        v2 = (b[1][0] - b[0][0], b[1][1] - b[0][1])
        n1, n2 = math.hypot(*v1), math.hypot(*v2)
        if n1 < tol or n2 < tol:
            continue
        cosang = max(-1.0, min(1.0, (v1[0] * v2[0] + v1[1] * v2[1]) / (n1 * n2)))
        total += math.degrees(math.acos(cosang))
    return total
