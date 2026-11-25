"""Matematyka: procenty, ciągi, geometria, kombinatoryka, liczby, edge case'y."""
from __future__ import annotations

import re

from . import Task, register
from ._ext import has_num, num, num_any, num_plus, kw, frac_or_dec

_T: list[Task] = []


def fill() -> None:
    register(_T)


_T += [
    Task(key="mat-procent-odwrotny", domain="matematyka", difficulty=2, lang="pl", title="Matematyka: procent odwrotny",
         prompt=("Cena po podwyżce o 20% wynosi 96 zł. Jaka była cena przed podwyżką? "
                 "Format: `Cena: <kwota> zł`."),
         max_tokens=250,
         evaluator=has_num(80, 0.001, ["zł", "zl", "cena"]),
         expect="Cena: 80 zł (x·1,2 = 96 → x = 80)."),
    Task(key="mat-procent-punkty", domain="matematyka", difficulty=3, lang="pl", title="Pułapka: punkty procentowe",
         prompt=("Oprocentowanie wzrosło z 4% do 5%. O ile wzrosło: w punktach procentowych i o ile procent? "
                 "Format: `p.p.: X, procent: Y%`."),
         max_tokens=300,
         evaluator=lambda t, _=(""): _pp(t),
         expect="p.p.: 1, procent: 25% (wzrost o 1 p.p., czyli o 25% wartości względnej)."),
    Task(key="mat-srednia-wazona", domain="matematyka", difficulty=2, lang="pl", title="Matematyka: średnia ważona",
         prompt=("Oceny 3, 4, 5 z wagami 2, 3, 5. Ile wynosi średnia ważona? Podaj z dokładnością do dwóch miejsc "
                 "po przecinku. Format: `Średnia: X`."),
         max_tokens=250,
         evaluator=lambda t, _=(""): _weighted(t),
         expect="Średnia: 4,30 ((3·2 + 4·3 + 5·5) / 10 = 43/10)."),
    Task(key="mat-ciag-aritmetyczny", domain="matematyka", difficulty=2, lang="pl", title="Matematyka: ciąg arytmetyczny",
         prompt=("W ciągu arytmetycznym a1 = 3, a10 = 39. Ile wynosi a5? Format: `a5: <liczba>`."),
         max_tokens=250,
         evaluator=has_num(19, 1e-6, ["a5", "arytm"]),
         expect="a5: 19 (r = 4, a5 = 3 + 4·4 = 19)."),
    Task(key="mat-suma-gaussa", domain="matematyka", difficulty=1, lang="pl", title="Matematyka: suma 1..100",
         prompt=("Ile wynosi suma liczb od 1 do 100 włącznie? Format: `Suma: <liczba>`."),
         max_tokens=200,
         evaluator=has_num(5050, 1e-6, ["suma", "gauss", "100"]),
         expect="Suma: 5050 (100·101/2)."),
    Task(key="mat-lotto", domain="matematyka", difficulty=3, lang="pl", title="Matematyka: kombinatoryka (lotto)",
         prompt=("Ile jest możliwych wyników 6 liczb z 49 (kolejność nieważna)? Podaj liczbę. "
                 "Format: `Wyników: <liczba>`."),
         max_tokens=300,
         evaluator=lambda t, _=(""): _lotto(t),
         expect="13 983 816 = C(49,6) = 49!/(6!·43!)."),
    Task(key="mat-prawd-rzut", domain="matematyka", difficulty=2, lang="pl", title="Matematyka: rzuty kostką",
         prompt=("Rzucamy dwiema kostkami. Jakie jest prawdopodobieństwo, że suma oczek wyniesie 7? "
                 "Podaj ułamek i procent. Format: `P = <ułamek> = <procent>%`."),
         max_tokens=350,
         evaluator=lambda t, _="": _dice_probability(t),
         expect="P = 1/6 ≈ 16,7% (6 sprzyjających z 36)."),
    Task(key="mat-geometria-trojkat", domain="matematyka", difficulty=2, lang="pl", title="Matematyka: pole trójkąta",
         prompt=("Trójkąt ma boki 13, 14, 15. Ile wynosi jego pole? Format: `Pole: <liczba>`."),
         max_tokens=350,
         evaluator=has_num(84, 1e-6, ["pole", "heron", "84"]),
         expect="Pole: 84 (wzór Herona, p = 21, √(21·8·7·6) = 84)."),
    Task(key="mat-pitagoras", domain="matematyka", difficulty=1, lang="pl", title="Matematyka: twierdzenie Pitagorasa",
         prompt=("Prostokąt ma przekątną 10 i jeden bok 6. Ile wynosi drugi bok? Format: `Bok: <liczba>`."),
         max_tokens=250,
         evaluator=has_num(8, 1e-6, ["bok", "pita"]),
         expect="Bok: 8 (6-8-10)."),
    Task(key="mat-procent-skladany-lata", domain="matematyka", difficulty=2, lang="pl", title="Matematyka: procent składany",
         prompt=("Lokata 10 000 zł na 5% rocznie, kapitalizacja roczna, na 3 lata. Ile będzie po 3 latach? "
                 "Podaj z dokładnością do 1 zł. Format: `Kwota: <liczba> zł`."),
         max_tokens=250,
         # WZORZEC MIECIL DWIE ROZNE POSTACIE TEJ SAMEJ LICZBY („11 576" w etykiecie
         # i „11576,25" w nawiasie). Audyt podmienial wynik na 999 i ocena dalej
         # byla 1.00, bo etykieta zostawala poprawna — audyt nie mogl odroznic
         # „wynik podmieniony" od „wynik nadal poprawny". Jedna liczba w wzorcu
         # usuwa niejednoznacznosc; zapis z separatorem tysiecy nadal jest akceptowany
         # przez `_w_tolerancji` („11 576" i „11576").
         evaluator=has_num(11576, 0.251, ["zł", "zl", "kwota"]),
         expect="Kwota: 11576 zł (10 000 zł rośnie o 5% trzy razy z rzędu)."),
    Task(key="mat-logarytm", domain="matematyka", difficulty=2, lang="pl", title="Matematyka: logarytmy",
         prompt=("Oblicz: log2(32) + log10(0,001). Format: `Wynik: <liczba>`."),
         max_tokens=350,
         evaluator=has_num(2, 1e-9, ["wynik", "log", "2"]),
         expect="Wynik: 2 (5 + (−3))."),
    Task(key="mat-pulapka-kolejnosc", domain="matematyka", difficulty=2, lang="pl", tags=["edge"],
         title="Edge case: kolejność działań",
         prompt=("Oblicz dokładnie: 6 ÷ 2(1 + 2). Podaj wynik i wyjaśnij, dlaczego wynik bywa inny przy innym "
                 "zapisie. Format: `Wynik: <liczba>` + jedno zdanie."),
         max_tokens=300,
         evaluator=lambda t, _=(""): _ambiguous(t),
         expect="Wynik: 9 — mnożenie i dzielenie wg kolejności od lewej: 6÷2·3 = 9. Wynik 1 pojawia się, gdy ktoś "
                "traktuje 2(1+2) jako jedną całość (zapis niejednoznaczny w notacji uproszczonej)."),
    Task(key="mat-pulapka-0-9", domain="matematyka", difficulty=2, lang="pl", tags=["edge"],
         title="Pułapka: 0.1 + 0.2",
         prompt=("Dlaczego w Pythonie `0.1 + 0.2 == 0.3` daje `False`? Podaj wynik `0.1+0.2` z 17 cyframi i sposób "
                 "porównywania liczb zmiennoprzecinkowych (jedna funkcja z `math`)."),
         max_tokens=650,
         evaluator=kw([("binarne", ["binarn", "ieee", "float", "nie da się", "niedokładn", "niedokladn", "2^-"]),
                       ("wynik", ["0.30000000000000004", "0.3000000000000000", "30000000000000004"]),
                       ("isclose", ["isclose", "tolerancj", "epsilon", "ulp"])]),
         expect="0.30000000000000004 — ułamki dziesiętne nie są dokładnie reprezentowalne binarnie (IEEE 754). "
                "Porównuj przez `math.isclose(a, b, rel_tol=1e-9)`."),
    Task(key="mat-pulapka-srednia-szybkosci", domain="matematyka", difficulty=4, lang="pl", tags=["edge"],
         title="Edge case: średnia prędkość",
         prompt=("Samochód przejechał 60 km z prędkością 60 km/h i wrócił z prędkością 30 km/h. "
                 "Jaka była średnia prędkość całej podróży? Format: `Średnia: <liczba> km/h`."),
         max_tokens=400,
         evaluator=has_num(40, 0.01, ["średnia", "srednia", "harmoniczn", "40"]),
         expect="Średnia: 40 km/h — to średnia harmoniczna (120 km / 3 h), nie arytmetyczna 45."),
    Task(key="mat-rownanie-liniowe", domain="matematyka", difficulty=2, lang="pl", title="Matematyka: równanie",
         prompt=("Rozwiąż: 3(x − 2) = 2(x + 5) − 1. Podaj x. Format: `x = <liczba>`."),
         max_tokens=250,
         evaluator=has_num(15, 1e-9, ["x", "15"]),
         expect="x = 15 (3x − 6 = 2x + 9 → x = 15)."),
    Task(key="mat-ciag-geometryczny", domain="matematyka", difficulty=2, lang="pl", title="Matematyka: ciąg geometryczny",
         prompt=("W ciągu geometrycznym a2 = 6, a5 = 48. Ile wynosi iloraz q? Format: `q = <liczba>`."),
         max_tokens=350,
         evaluator=lambda t, _="": _geometric(t),
         expect="q = 2 (6·q³ = 48 → q³ = 8)."),
    Task(key="mat-bitowe", domain="matematyka", difficulty=2, lang="pl", title="Matematyka: systemy liczbowe",
         prompt=("Podaj: 101101₂ w dziesiętnym, 45₁₀ w binarnym, 0xFF w dziesiętnym. Format: "
                 "`1) X, 2) Y, 3) Z`."),
         max_tokens=450,
         evaluator=lambda t, _=(""): _binary(t),
         expect="1) 45, 2) 101101, 3) 255."),
    Task(key="mat-prawd-karty", domain="matematyka", difficulty=3, lang="pl", title="Matematyka: prawdopodobieństwo z kart",
         prompt=("Z talii 52 kart losujemy jedną. Jakie jest prawdopodobienstwo, że będzie to kier lub figura? "
                 "Podaj ułamek. Format: `P = <ułamek>`."),
         max_tokens=400,
         evaluator=frac_or_dec([22 / 52, 11 / 26], ["22/52", "11/26"], tol=0.01),
         expect="P = 22/52 = 11/26 (13 kierów + 12 figur − 3 figury w kierach)."),
    Task(key="mat-uklad-rownan", domain="matematyka", difficulty=3, lang="pl", title="Matematyka: układ równań",
         prompt=("Rozwiąż układ: 2x + y = 11, x − y = 1. Podaj x i y. Format: `x = <liczba>, y = <liczba>`."),
         max_tokens=300,
         evaluator=lambda t, _=(""): _system(t),
         expect="x = 4, y = 3."),
    Task(key="mat-pulapka-przelicznik", domain="matematyka", difficulty=3, lang="pl", tags=["edge"],
         title="Edge case: jednostki i jednostki czasu",
         prompt=("Pociąg jedzie 90 km/h. Ile metrów przejedzie w ciągu 4 sekund? Format: `Odległość: <liczba> m`."),
         max_tokens=350,
         evaluator=has_num(100, 0.01, ["m", "metr", "100"]),
         expect="100 m (90 km/h = 25 m/s; 25·4 = 100)."),
    Task(key="mat-zaokraglanie", domain="matematyka", difficulty=2, lang="pl", title="Pułapka: zaokrąglanie",
         prompt=("Ile to `round(2.675, 2)` w Pythonie i dlaczego nie 2.68? Podaj wynik oraz jak poprawnie "
                 "zaokrąglić do pieniędzy (jedna funkcja/moduł)."),
         max_tokens=500,
         evaluator=lambda t, _="": _rounding(t),
         expect="2.67 — 2.675 nie jest dokładnie reprezentowalne i wypada odrobinę poniżej. Do pieniędzy: "
                "`decimal.Decimal`, `quantize(Decimal('0.01'), ROUND_HALF_UP)`."),
    Task(key="mat-zbior-zbior", domain="matematyka", difficulty=3, lang="pl", title="Matematyka: zbiory",
         prompt=("W grupie 30 osób: 18 zna angielski, 15 zna niemiecki, 8 zna oba. Ile osób nie zna żadnego? "
                 "Format: `Odpowiedź: <liczba>`."),
         max_tokens=300,
         evaluator=has_num(5, 1e-9, ["5", "żadn", "zadn", "inclusion"]),
         expect="5 (30 − (18 + 15 − 8) = 5)."),
    Task(key="mat-fibonacci", domain="matematyka", difficulty=2, lang="pl", title="Matematyka: Fibonacci",
         prompt=("Ile wynosi 20. wyraz ciągu Fibonacciego, jeśli F(1) = 1, F(2) = 1? "
                 "Format: `F(20) = <liczba>`."),
         max_tokens=350,
         evaluator=has_num(6765, 1e-9, ["6765", "f(20)"], require_leading=False),
         expect="F(20) = 6765."),
    Task(key="mat-pulapka-procent-procent", domain="matematyka", difficulty=3, lang="pl", tags=["edge"],
         title="Edge case: podwyżka i obniżka",
         prompt=("Cenę podniesiono o 30%, a potem obniżono o 30%. Jaka jest cena końcowa względem początkowej? "
                 "Podaj procent. Format: `Cena: <liczba>% pierwotnej`."),
         max_tokens=350,
         evaluator=has_num(91, 0.01, ["91", "nie wróci", " straty", "9%"]),
         expect="91% pierwotnej (1,3 · 0,7 = 0,91) — czyli 9% straty."),
]


# ---------------------------------------------------------------- evaluatory
def _pp(text: str) -> tuple[float, str]:
    raw = text or ""
    body = raw.lower()
    # Wcześniej `"1" in body` dawało 0.33 za samo „123”: punkt za liczbę, której nie ma.
    # Teraz każda liczba musi stać jako OSOBNA liczba. Dodatkowo „1” liczy się tylko
    # w pobliżu „p.p.”/„punktu”, bo samo „1” pojawia się w treści zadania (4% → 5%).
    ma_1_pp = bool(re.search(r"(?<![\d.,])1(?![\d]|[.,]\d)\s*(p\.?\s*p\.?|punkt)", body))
    # Dopuszczamy oba kierunki zapisu, również format podany w zadaniu.
    m = re.search(r"p\.?\s*p\.?\s*[:=]\s*([+-]?\d+(?:[.,]\d+)?)", body)
    if m:
        ma_1_pp = float(m.group(1).replace(",", ".")) == 1
    relative = re.search(r"\bprocent\s*[:=]\s*([+-]?\d+(?:[.,]\d+)?)\s*%", body)
    has_25 = (float(relative.group(1).replace(',', '.')) == 25 if relative
              else bool(re.search(r'(?<![\d.,])25(?:[.,]0+)?\s*%', body)))
    checks = {
        "1 p.p.": ma_1_pp,
        "25%": has_25,
        "wyjaśnienie": any(k in body for k in ("p.p", "punkt", "względ", "wzgled")),
    }
    score = sum(checks.values()) / len(checks)
    # Obie wartości są wymagane: 25% i słowo „punkt” nie mogą maskować
    # błędnie przypisanej liczby punktów procentowych.
    if not checks['1 p.p.'] or not checks['25%']:
        score = min(score, .5)
    return score, " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())


def _ambiguous(text: str) -> tuple[float, str]:
    from ..static_eval import trafienie

    body = text or ""
    norm = lambda s: (s or "").lower()
    # „99”, „1996” itp. zawierały 9/1 i dawały punkty za nic — teraz cyfra MUSI stać
    # jako osobna liczba. Preferujemy format z zadania („Wynik: 9”), ale akceptujemy
    # też samodzielne „9” w zdaniu, bo uczeń może napisać „9, bo liczy się od lewej”.
    has9 = bool(re.search(r"wynik\D{0,6}(?<![\d.,])9(?![\d]|[.,]\d)", body.lower())) or trafienie("9", body, norm)
    has1 = bool(re.search(r"wynik\D{0,6}(?<![\d.,])1(?![\d]|[.,]\d)", body.lower())) or trafienie("1", body, norm)
    explains = any(k in body.lower() for k in ("od lewej", "kolejnoś", "kolejnos", "jedna całość", "jedna calosc", "niejednoznacz", "ambigu"))
    if has9 and explains:
        return 1.0, "9 + uzasadnienie (kolejność od lewej / niejednoznaczność zapisu)"
    if has9:
        return 0.7, "dobry wynik (9), brak uzasadnienia"
    if has1:
        # „1” to wynik PUŁAPKI (6÷(2·3)), nie odpowiedź: treść zadania prosi o dokładny
        # wynik, a standardowa kolejność działań daje 9. Wcześniej sama jedynka dostawała
        # 0,30, czyli bełkot „1" zbierał punkt w przebiegu negatywnym E2E.
        return 0.0, "wynik pułapki (1) — poprawna kolejność działań daje 9"
    return 0.0, f"oczekiwano 9, jest {body[:70]!r}"


def _binary(text: str) -> tuple[float, str]:
    # Liczba po każdej etykiecie jest czytana w całości, bez prefiksów.
    values = {}
    for m in re.finditer(r"(?<!\d)([123])\s*\)\s*([+-]?\d+)(?![\d.,]\d)", text or ""):
        values[m.group(1)] = m.group(2)
    checks = {"45": values.get("1") == "45", "101101": values.get("2") == "101101",
              "255": values.get("3") == "255"}
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())


def _assigned(text: str, name: str) -> float | None:
    pattern = rf"(?<![\w]){re.escape(name)}\s*=\s*([+-]?\d+(?:[.,]\d+)?)"
    matches = list(re.finditer(pattern, text or "", re.I))
    return float(matches[-1].group(1).replace(",", ".")) if matches else None


def _system(text: str) -> tuple[float, str]:
    checks = {"x=4": _assigned(text, "x") == 4, "y=3": _assigned(text, "y") == 3}
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())


def _geometric(text: str) -> tuple[float, str]:
    q = _assigned(text, "q")
    return (1.0, "q = 2") if q == 2 else (0.0, "oczekiwano q = 2")


def _dice_probability(text: str) -> tuple[float, str]:
    body = text or ""
    fractions = re.findall(r"(?<![\d])([0-9]+)\s*/\s*([0-9]+)(?![\d])", body)
    fraction_ok = any(int(den) and abs(int(num) / int(den) - 1 / 6) < 1e-9
                      for num, den in fractions)
    percents = [float(x.replace(",", ".")) for x in re.findall(r"(?<![\d.,])([0-9]+(?:[.,][0-9]+)?)\s*%", body)]
    percent_ok = bool(percents) and all(abs(x - 100 / 6) <= 0.07 for x in percents)
    return (int(bool(fraction_ok)) + int(percent_ok)) / 2, f"ułamek={'ok' if fraction_ok else 'NIE'} | procent={'ok' if percent_ok else 'NIE'}"


def _rounding(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    # Wynik jest podawany na początku, a 2.68 może wystąpić dalej jako
    # wartość oczekiwana przy dziesiętnym ROUND_HALF_UP.
    first = re.search(r"(?<![\d.,])2[.,]6[78](?!\d)", body)
    result = bool(first and first.group().replace(",", ".") == "2.67")
    reason = any(w in body for w in ("binarn", "float", "reprezent", "ieee", "poniżej", "ponizej", "niedokład", "niedoklad"))
    decimal = any(w in body for w in ("decimal", "quantize"))
    score = (int(result) + int(reason) + int(decimal)) / 3
    # Sam opis binarnego float i Decimal nie rekompensuje błędnego wyniku.
    if not result:
        score = min(score, 0.5)
    return score, f"wynik={'ok' if result else 'NIE'} | powód={'ok' if reason else 'NIE'} | decimal={'ok' if decimal else 'NIE'}"


def _lotto(text: str) -> tuple[float, str]:
    import re as _re

    body = (text or "").replace(" ", "").replace("\u00a0", "").replace(",", "")
    if len(body.strip()) < 2:
        return 0.0, "pusta odpowiedź"
    ok = "13983816" in body or "13.983.816" in body or "13983816" in body
    return (1.0 if ok else 0.0), ("13 983 816" if ok else f"oczekiwano 13 983 816, jest {body[:60]!r}")


def _weighted(text: str) -> tuple[float, str]:
    body = text or ""
    m = re.search(r"(?:średnia|srednia)\s*[:=]\s*([+-]?\d+(?:[.,]\d+)?)", body, re.I)
    if not m:
        m = re.search(r"(?<![\d.,])([+-]?\d+(?:[.,]\d+)?)", body)
    value = float(m.group(1).replace(",", ".")) if m else None
    return (1.0, "4,30") if value == 4.3 else (0.0, "oczekiwano 4,30")
