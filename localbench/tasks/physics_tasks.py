"""Fizyka: kinematyka, dynamika, energia, elektryczność, fale, termodynamika."""
from __future__ import annotations

from . import Task, register
from ._ext import has_num, kw

_T: list[Task] = []


def fill() -> None:
    register(_T)


_T += [
    Task(key="fiz-droga-hamowania", domain="fizyka", difficulty=2, lang="pl", title="Fizyka: droga hamowania",
         prompt=("Samochód jadący 20 m/s hamuje z przyspieszeniem −5 m/s². Jaką drogę przejedzie do zatrzymania? "
                 "Format: `Droga: <liczba> m`."),
         max_tokens=400,
         evaluator=has_num(40, 0.01, ["droga", "m", "40"]),
         expect="Droga: 40 m (s = v²/(2a) = 400/10)."),
    Task(key="fiz-swobodny-spadek", domain="fizyka", difficulty=2, lang="pl", title="Fizyka: swobodny spadek",
         prompt=("Ciało spada swobodnie z 45 m (g = 10 m/s², pomijamy opór). Po jakim czasie uderzy w ziemię? "
                 "Format: `t = <liczba> s`."),
         max_tokens=300,
         evaluator=has_num(3, 0.01, ["s", "3", "sekund"]),
         expect="t = 3 s (h = ½gt² → 45 = 5t²)."),
    Task(key="fiz-energia-kinetyczna", domain="fizyka", difficulty=1, lang="pl", title="Fizyka: energia kinetyczna",
         prompt=("Ciało o masie 2 kg porusza się z prędkością 10 m/s. Ile wynosi energia kinetyczna? "
                 "Format: `Ek = <liczba> J`."),
         max_tokens=300,
         evaluator=has_num(100, 0.01, ["j", "dzul", "ek"]),
         expect="Ek = 100 J (½·2·10²)."),
    Task(key="fiz-moc", domain="fizyka", difficulty=2, lang="pl", title="Fizyka: moc i praca",
         prompt=("Silnik podnosi 50 kg na wysokość 6 m w 4 s (g = 10 m/s²). Jaka jest średnia moc? "
                 "Format: `P = <liczba> W`."),
         max_tokens=700,
         evaluator=has_num(750, 0.5, ["w", "wat", "moc"]),
         expect="P = 750 W (W = mgh = 3000 J, P = 3000/4)."),
    Task(key="fiz-obwod-ohm", domain="fizyka", difficulty=1, lang="pl", title="Fizyka: prawo Ohma",
         prompt=("Napięcie 12 V na oporniku 4 Ω. Podaj prąd i moc wydzielaną na oporniku. "
                 "Format: `I = <liczba> A, P = <liczba> W`."),
         max_tokens=700,
         evaluator=lambda t, _=(""): _ohm(t),
         expect="I = 3 A, P = 36 W (U²/R)."),
    Task(key="fiz-oporniki", domain="fizyka", difficulty=2, lang="pl", title="Fizyka: łączenie oporników",
         prompt=("Dwa oporniki 6 Ω i 3 Ω połączone równolegle. Jaka jest oporność zastępcza? "
                 "Format: `R = <liczba> Ω`."),
         max_tokens=300,
         evaluator=has_num(2, 0.01, ["ω", "om", "r"]),
         expect="R = 2 Ω (1/R = 1/6 + 1/3)."),
    Task(key="fiz-fala", domain="fizyka", difficulty=2, lang="pl", title="Fizyka: fala i częstotliwość",
         prompt=("Fala ma długość 0,5 m i częstotliwość 440 Hz. Ile wynosi prędkość rozchodzenia? "
                 "Format: `v = <liczba> m/s`."),
         max_tokens=300,
         evaluator=has_num(220, 0.01, ["m/s", "v", "220"]),
         expect="v = 220 m/s (v = λf)."),
    Task(key="fiz-cieplo", domain="fizyka", difficulty=2, lang="pl", title="Fizyka: ciepło właściwe",
         prompt=("Ile energii trzeba, by ogrzać 2 kg wody o 30 K? Ciepło właściwe wody 4200 J/(kg·K). "
                 "Podaj w kJ. Format: `Q = <liczba> kJ`."),
         max_tokens=700,
         evaluator=has_num(252, 0.5, ["kj", "252", "q"]),
         expect="Q = 252 kJ (2·4200·30 = 252 000 J)."),
    Task(key="fiz-pulapka-ciezar-masa", domain="fizyka", difficulty=2, lang="pl", tags=["edge"],
         title="Edge case: masa a ciężar",
         prompt=("Ciało ma masę 10 kg. Ile wynosi jego ciężar na Ziemi (g = 9,81) i na Księżycu (g = 1,62)? "
                 "Podaj w niutonach. Format: `Ziemia: X N, Księżyc: Y N`."),
         max_tokens=300,
         evaluator=lambda t, _=(""): _weight(t),
         expect="Ziemia: 98,1 N, Księżyc: 16,2 N — masa się nie zmienia, ciężar tak."),
    Task(key="fiz-pulapka-srednia-predkosc", domain="fizyka", difficulty=3, lang="pl", tags=["edge"],
         title="Edge case: prędkość średnia a średnia prędkości",
         prompt=("Rowerzysta jedzie 30 km z 15 km/h i 30 km z 30 km/h. Podaj prędkość średnią (nie średnią "
                 "prędkości). Format: `v_śr = <liczba> km/h`."),
         max_tokens=400,
         evaluator=has_num(20, 0.01, ["km/h", "20", "harmoniczn"]),
         expect="v_śr = 20 km/h (60 km / 3 h)."),
    Task(key="fiz-ruch-po-okregu", domain="fizyka", difficulty=3, lang="pl", title="Fizyka: przyspieszenie dośrodkowe",
         prompt=("Ciało porusza się po okręgu o promieniu 2 m z prędkością 6 m/s. Ile wynosi przyspieszenie "
                 "dośrodkowe? Format: `a = <liczba> m/s²`."),
         max_tokens=300,
         evaluator=has_num(18, 0.01, ["m/s", "18", "dośrodk", "dosrodk"]),
         expect="a = 18 m/s² (v²/r = 36/2)."),
    Task(key="fiz-energia-potencjalna", domain="fizyka", difficulty=1, lang="pl", title="Fizyka: energia potencjalna",
         prompt=("Ciało 5 kg na wysokości 4 m (g = 10). Energia potencjalna? Format: `Ep = <liczba> J`."),
         max_tokens=450,
         evaluator=has_num(200, 0.01, ["j", "200"]),
         expect="Ep = 200 J (mgh)."),
    Task(key="fiz-ped", domain="fizyka", difficulty=3, lang="pl", title="Fizyka: pęd i zderzenie",
         prompt=("Ciało 2 kg z 3 m/s zderza się niesprężyście z ciałem 4 kg w spoczynku (zlepiają się). "
                 "Jaka jest prędkość po zderzeniu? Format: `v = <liczba> m/s`."),
         max_tokens=700,
         evaluator=has_num(1, 0.01, ["m/s", "pęd", "ped", "1"]),
         expect="v = 1 m/s (2·3 = 6 kg·m/s; m = 6 kg)."),
    Task(key="fiz-pulapka-jednostki", domain="fizyka", difficulty=3, lang="pl", tags=["edge"],
         title="Edge case: jednostki (km/h → m/s)",
         prompt=("Ciało ma prędkość 72 km/h. Podaj ją w m/s i wyjaśnij jedną linią, przez co się dzieli. "
                 "Format: `v = <liczba> m/s`."),
         max_tokens=350,
         evaluator=has_num(20, 0.01, ["m/s", "3.6", "3,6", "3600"]),
         expect="v = 20 m/s (dzielisz przez 3,6, bo 1 km/h = 1000/3600 m/s)."),
    Task(key="fiz-opor-przewodu", domain="fizyka", difficulty=3, lang="pl", title="Fizyka: opór przewodu",
         prompt=("Przewód miedziany o długości 100 m i przekroju 2 mm². Rezystywność miedzi 0,017 Ω·mm²/m. "
                 "Ile wynosi opór? Format: `R = <liczba> Ω`."),
         max_tokens=400,
         evaluator=lambda t, _=(""): _resistance(t),
         expect="R = 0,85 Ω (ρl/S = 0,017·100/2)."),
]


def _ohm(text: str) -> tuple[float, str]:
    import re as _re

    body = (text or "").lower()
    if len(body.strip()) < 3:
        return 0.0, "pusta odpowiedź"
    has_i = bool(_re.search(r"\bi\s*=\s*3\b|\b3\s*a\b|\b3\s*amper", body))
    has_p = bool(_re.search(r"\bp\s*=\s*36\b|\b36\s*w\b|\b36\s*wat", body))
    if has_i and has_p:
        return 1.0, "I=3 A, P=36 W"
    if has_i or has_p:
        return 0.4, f"częściowo: I={has_i}, P={has_p}"
    return 0.0, f"brak I=3 A i P=36 W: {body[:60]!r}"


def _weight(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    checks = {"Ziemia 98,1": ("98" in body), "Księżyc 16,2": ("16" in body)}
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())


def _resistance(text: str) -> tuple[float, str]:
    import re as _re

    body = (text or "").replace(",", ".")
    if len(body.strip()) < 2:
        return 0.0, "pusta odpowiedź"
    ok = bool(_re.search(r"0\.85|0,85", body)) or bool(_re.search(r"\b85\b", body))
    return (1.0 if ok else 0.0), ("0,85 Ω" if ok else f"oczekiwano 0,85 Ω, jest {body[:60]!r}")
