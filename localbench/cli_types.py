"""Pomocnicze walidatory i diagnostyka argumentów CLI."""
from __future__ import annotations

import argparse
import math
import os
import sys


def _ostrzez_o_braku_ustawien(path: str | None) -> None:
    """Ostrzeż o braku widocznej ścieżki w chwili kontroli; nie blokuj runu."""
    if path and not os.path.exists(path):
        print(f"UWAGA: nie odnaleziono pliku ustawień {path!r} lub jest niedostępny; "
              "może zostać pominięty. Sprawdź ścieżkę i rzeczywiste ustawienia.", file=sys.stderr)


def _ostrzez_rozne_typy_rownych_nazw(a: object, b: object, sprawdz: bool) -> None:
    """Jednomodelowa uwaga, nie zmienia równości ani reguł scalenia."""
    if sprawdz and type(a) is not type(b) and a == b:
        print("UWAGA: typy nazw modeli różnią się, lecz porównują się równo; reguły scalania bez zmian")


def _bezpieczny_klucz_polecenia(klucz: object) -> bool:
    """Wąskie słownictwo dla kopiowanego polecenia, nie walidacja całego rejestru.

    Bez spacji, metaznaków powłoki i początkowego myślnika; litery Unicode
    zachowane, bo występują w bieżących identyfikatorach zadań.
    """
    return (isinstance(klucz, str) and bool(klucz)
            and (klucz[0].isalnum() or klucz[0] == "_")
            and all(c.isalnum() or c in "._-" for c in klucz))


def _liczba_jobs(tekst: str) -> int:
    """Walidator `--jobs`: dodatnia liczba całkowita.

    Bez tego `--jobs 0` i `--jobs -1` przechodziły przez parser bez słowa,
    a `run_quality` normalizowało je po cichu do 1 (`max(1, ...)`). Użytkownik
    był przekonany, że puścił przebieg równoległy, dostawał sekwencyjny
    i nie miał o tym żadnej informacji.
    """
    try:
        wartosc = int(tekst)
    except ValueError:
        raise argparse.ArgumentTypeError(f"--jobs wymaga liczby całkowitej, jest {tekst!r}")
    if wartosc < 1:
        raise argparse.ArgumentTypeError(
            f"--jobs musi być >= 1 (jest {wartosc}). Dla przebiegu sekwencyjnego "
            f"użyj --jobs 1 albo pomiń flagę.")
    return wartosc


def _dodatnia_liczba(tekst: str) -> int:
    try:
        wartosc = int(tekst)
    except ValueError:
        raise argparse.ArgumentTypeError("wymagana dodatnia liczba całkowita") from None
    if wartosc < 1:
        raise argparse.ArgumentTypeError("wymagana dodatnia liczba całkowita")
    return wartosc


def _skonczona_temperatura(tekst: str) -> float:
    try:
        wartosc = float(tekst)
    except ValueError:
        raise argparse.ArgumentTypeError("--temperature wymaga liczby") from None
    if not math.isfinite(wartosc):
        raise argparse.ArgumentTypeError("--temperature wymaga skończonej liczby")
    return wartosc


