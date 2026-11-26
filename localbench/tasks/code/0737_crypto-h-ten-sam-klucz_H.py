"""crypto-h-ten-sam-klucz — Kryptografia: szyfrowanie i podpis na jednym kluczu

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="crypto-h-ten-sam-klucz", domain="kryptografia", difficulty=3,
             tags=["edge", "statyczna"],
             title="Kryptografia: szyfrowanie i podpis na jednym kluczu",
             prompt=(
                 "Zespół używa jednej pary kluczy do szyfrowania i do podpisywania. Wyjaśnij, "
                 "dlaczego to błąd, i opisz, do czego służy każdy z dwóch kluczy w parze."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["podpis", "podpisywan", "uwierzytelnien", "autentyczn", "tożsamośc", "tozsamosc"],
                 ["prywatn", "tajny", "sekretn", "nie ujawnia"],
                 ["publiczn", "jawn", "otwart", "weryfikacj"],
                 ["właściciel", "wlasciciel", "autor", "kto wysłał", "kto wyslal", "kto utworzył", "kto utworzyl"],
             ]),
             solution=(
                 "Klucze w parze mają różne zadania. SZYFROWANIE chroni treść: nadawca używa "
                 "klucza PUBLICZNEGO odbiorcy, a odbiorca odszyfrowuje swoim PRYWATNYM — tu "
                 "klucz publiczny może znać cały świat. PODPIS dowodzi AUTORSTWA i integralności: "
                 "twórca podpisuje swoim PRYWATNYM, a każdy weryfikuje PUBLICZNYM — więc podpis "
                 "identyfikuje WŁAŚCICIELA klucza prywatnego. Użycie jednej pary do obu celów "
                 "zaciera to rozróżnienie i otwiera ataki: podpisana wiadomość może być "
                 "odtworzona jako szyfrogram, a odszyfrowanie staje się dowodem tożsamości. "
                 "Praktyka: osobne klucze (i osobne certyfikaty) do szyfrowania i do podpisu, "
                 "z różnymi okresami ważności i różnym przechowywaniem."
             ),
             expect="Szyfrowanie kluczem publicznym odbiorcy, podpis kluczem prywatnym autora; nie mieszać celów.")
]


def fill() -> None:
    register(_T)
