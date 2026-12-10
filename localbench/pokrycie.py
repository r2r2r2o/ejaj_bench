"""Stan pokrycia — JEDNA definicja progu i stanu dla raportu, CLI, resume i audytu.

Dlaczego osobny moduł, a nie `localbench.scoring`: `report.py` bywa uruchamiany
poza repozytorium i na świeżym checkoutcie, a `from .scoring import ...` wciąga
`localbench.tasks`, czyli budowę rejestru 1786 zadań. Ten plik nie importuje
niczego z pakietu — może więc być jedynym właścicielem definicji.

Dlaczego stan w ogóle istnieje (kontrakt, pkt 3 w `docs/walidacja-rdzenia.md`):
sam procent zachęca do porównań, których nie uzasadnia. Zmierzone na prawdziwej
`score_pct` (tamże, pkt 3): dwa zadania o równych wagach z ocenami 1 i 0 dają
50%, a po oznaczeniu drugiego jako awarię infrastruktury ta sama funkcja daje
100% z JEDNEGO ocenionego. Ta druga liczba jest prawdziwa i bez mianownika
nie do obrony. Dlatego wynik idzie w parze z liczbą ocenionych i zaplanowanych,
a pokrycie niepełne jest podpisane jako niepełne, a nie jako ranking.

Trzy stany, nie dwa:
  * `pelne`    — mianownikiem jest plan, a pokrycie sięga progu;
  * `niepelne` — mianownikiem jest plan, pokrycie jest pod progiem;
  * `nieznane` — NIE WIADOMO, ile było zaplanowane. To nie ostrożność stylistyczna:
    `scoring.summarize()` bez argumentu `planned` przyjmuje mianownik
    „ile zapisaliśmy”, więc `coverage_pct == 100,00` znaczy tylko „każda znana
    odpowiedź ma ocenę”, a nie „każde zaplanowane zadanie wysłano”.
"""
from __future__ import annotations

from typing import Any

# Próg „pokrycie wystarczające, żeby w ogóle porównywać”. Dawniej ta sama liczba
# była wpisana w trzech miejscach `report.py` (sort tabeli konsoli, sort tabeli
# markdown, wybór `winner()`) oraz w audycie liczników — zmiana progu oznaczała
# ciche rozjeżdżanie się definicji.
PROG_POKRYCIA = 90.0

# Skąd wziął się mianownik pokrycia. Wartości trafiają do dokumentu wynikowego.
BAZA_PLAN = "plan"                 # deklaracja planu (RunSpec / planned_keys)
BAZA_ZAPISANE = "zapisane"         # tylko to, co zapisaliśmy w rekordach
BAZA_NIEZNANA = "nieznana"         # dokument starszy niż to pole, bez śladu polityki

STANY = ("pelne", "niepelne", "nieznane")


def _liczba(wartosc: Any) -> float | None:
    """Liczba z dowolnego zapisu (`45.5`, `"45.5"`, `"45,5"`), inaczej `None`.

    Pliki wynikowe bywają pisane ręcznie albo przez starsze wersje harnessu.
    Wyjątek przy okazji stanu pokrycia byłby najgorszym możliwym scenariuszem:
    pole, które ma tylko pomagać w porównaniu, położyłoby cały raport.
    """
    if wartosc is None or isinstance(wartosc, bool):
        return None
    if isinstance(wartosc, str):
        try:
            wartosc = float(wartosc.strip().replace(",", "."))
        except ValueError:
            return None
    try:
        return float(wartosc)
    except (TypeError, ValueError):
        return None


def baza_pokrycia(podsumowanie: Any) -> str:
    """Wartość `BAZA_*` dla dokumentu; `nieznana`, gdy dokument jej nie deklaruje."""
    if not isinstance(podsumowanie, dict):
        return BAZA_NIEZNANA
    zadeklarowana = podsumowanie.get("coverage_basis")
    if zadeklarowana in (BAZA_PLAN, BAZA_ZAPISANE, BAZA_NIEZNANA):
        return zadeklarowana
    # Pliki z `resume` znają mianownik z deklarowanego planu, ale nie znają tego
    # pola (powstało później). Ich polityka jest dowodem — i tylko ich.
    polityka = podsumowanie.get("coverage_policy")
    if isinstance(polityka, dict) and polityka.get("basis") == "declared_planned_keys":
        return BAZA_PLAN
    return BAZA_NIEZNANA


def stan_pokrycia(podsumowanie: Any) -> str:
    """`pelne` | `niepelne` | `nieznane` — ta sama definicja w raporcie i w CLI."""
    if baza_pokrycia(podsumowanie) != BAZA_PLAN:
        return "nieznane"
    wartosc = _liczba(podsumowanie.get("coverage_pct")) if isinstance(podsumowanie, dict) else None
    if wartosc is None:
        return "nieznane"
    return "pelne" if wartosc >= PROG_POKRYCIA else "niepelne"


def para_ocenione_zaplanowane(podsumowanie: Any) -> tuple[int | None, int | None]:
    """Para `(ocenione, zaplanowane)` z dokumentu. `None` = pola nie ma, nie zgadujemy.

    `ocenione` to `answered_tasks` (rekordy bez błędu), `zaplanowane` to
    `expected_tasks` — czyli mianownik, z którego liczony jest `coverage_pct`.
    """
    if not isinstance(podsumowanie, dict):
        return None, None

    def _int(nazwa: str) -> int | None:
        wartosc = podsumowanie.get(nazwa)
        if isinstance(wartosc, bool) or wartosc is None:
            return None
        try:
            przeliczona = int(wartosc)
        except (TypeError, ValueError):
            return None
        return przeliczona if przeliczona >= 0 else None

    return _int("answered_tasks"), _int("expected_tasks")


def etykieta_stanu(stan: str) -> str:
    """Etykieta do wykrotu. `pelne` jest bez etykiety — oznaczamy niepełne, nie normalne."""
    return {"niepelne": "NIEPEŁNY", "nieznane": "mianownik bez planu"}.get(stan, "")
