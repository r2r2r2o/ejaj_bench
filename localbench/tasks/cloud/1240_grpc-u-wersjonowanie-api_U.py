"""grpc-u-wersjonowanie-api — gRPC: dwie wersje kontraktu, jeden serwer

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="grpc-u-wersjonowanie-api", domain="grpc", difficulty=5,
             tags=["statyczna"],
             title="gRPC: dwie wersje kontraktu, jeden serwer",
             prompt=(
                 "Klientów nie da się zaktualizować naraz, a kontrakt trzeba zmienić w sposób "
                 "niekompatybilny. Opisz strategię i wskaż, co jest najtrudniejsze przy "
                 "współistnieniu wersji."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["pakiet", "pakietu", "namespace", "przestrzeń nazw", "przestrzen nazw", "wersj", "v2", "ścieżk", "sciezk"],
                 ["zgodnoś", "zgodnos", "kompatybiln", "stary klient", "wstecz", "równolegle", "rownolegle"],
                 ["tłumacz", "tlumacz", "adapter", "most", "konwersj", "mapowan", "warstw"],
                 ["deprecat", "wycof", "wyłącz", "wylacz", "usunięc", "usuniec", "stopniow", "migracj"],
                 ["telemetr", "metryk", "użycie", "uzycie", "który klient", "ktory klient", "wersji w użyciu", "monitor"],
             ]),
             solution=(
                 "Zmiana niekompatybilna wymaga NOWEJ PRZESTRZENI NAZW/Pakietu (v2) obok "
                 "starej, a nie modyfikacji istniejącego kontraktu — obie wersje działają "
                 "RÓWNOLEGLE, a stary KLIENT dostaje to, co dostawał. Serwer wdraża oba "
                 "serwisy, a wspólną logikę trzyma pod spodem; jeśli model danych się różni, "
                 "potrzebna jest warstwa TŁUMACZĄCA (ADAPTER), który mapuje stare żądania na "
                 "nowe. Najtrudniejsze są trzy rzeczy: (1) MIGRACJA po stronie klientów — "
                 "trzeba ich ZNALEŹĆ, a bez TELEMETRII mierzącej UŻYCIE poszczególnych WERSJI "
                 "nikt nie wie, kogo jeszcze blokuje wyłączenie; (2) okres WSPÓŁISTNIENIA — "
                 "obie wersje trzeba utrzymywać i testować, więc długość tego okresu musi mieć "
                 "właściciela i termin; (3) WYCOFANIE: oznaczenie jako przestarzałe, ostrzeżenia "
                 "w metadanych, potem twarde WYŁĄCZENIE w ogłoszonym terminie. Bez etapów "
                 "pośrednich powstaje albo wieczne utrzymywanie dwóch światów, albo zerwanie "
                 "klienta w piątek wieczorem."
             ),
             expect="Nowy pakiet v2 obok starego, adapter, telemetria użycia wersji, etapowe wycofanie.")
]


def fill() -> None:
    register(_T)
