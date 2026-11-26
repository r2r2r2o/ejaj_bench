"""wcf-h-serializacja-typy — WCF: pole w odpowiedzi jest puste mimo ustawionej wartości

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wcf-h-serializacja-typy", domain="wcf", difficulty=3,
             tags=["edge", "statyczna"],
             title="WCF: pole w odpowiedzi jest puste mimo ustawionej wartości",
             prompt=(
                 "Serwer zwraca obiekt z wypełnionymi danymi, ale u klienta część pól jest pusta. "
                 "Wyjaśnij, co decyduje o tym, które pola przechodzą przez granicę, i jak to "
                 "naprawić."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["serializacj", "serializowan", "szeregowanie", "kontrakt danych", "atrybut"],
                 ["prywatn", "publiczn", "pole", "właściwośc", "wlasciwosc", "getter", "setter", "dostęp", "dostep"],
                 ["oznacz", "oznaczen", "adnotacj", "atrybut", "deklaracj", "konfiguracj"],
                 ["domyśln", "domysln", "null", "pominięt", "pominiety", "ignorowan"],
             ]),
             solution=(
                 "Przez granicę przechodzi tylko to, co SERIALIZATOR uzna za część KONTRAKTU "
                 "DANYCH: zależą od tego OZNACZENIA/ATRYBUTY, widoczność członków (POLA "
                 "PRYWATNE i WŁAŚCIWOŚCI bez odpowiednich akcesorów wypadają), a także "
                 "KONFIGURACJA samego serializatora (tryb opt-in kontra opt-out). Dlatego obiekt "
                 "może mieć wartość u nadawcy, a u odbiorcy puste pole — nie ma błędu, jest "
                 "tylko POMINIĘTY element. Kwalifikacja: przy kontrakcie OZNACZENIOWYM "
                 "jawnie OZNACZONY (ADNOTACJA, ATRYBUT, DEKLARACJA) członek PRYWATNY też się "
                 "serializuje — pole przechodzi, bo je OZNACZONO, nie dlatego że jest publiczne. "
                 "Naprawa: jawnie OZNACZYĆ członki, które mają być przesyłane, użyć WŁAŚCIWOŚCI "
                 "z publicznym GETTEREM i SETTEREM, sprawdzić ustawienia serializacji "
                 "(kolejność, tryb, nazwy elementów) i czy nie wykluczono pola (IGNOROWANE). "
                 "Diagnostyka: przechwycić surowy komunikat i zobaczyć, czy pole w ogóle jest "
                 "w XML/JSON — to od razu rozstrzyga, czy problem jest w umowie, czy w logice. "
                 "Wartości DOMYŚLNE i NULL bywają dodatkowo pomijane w komunikacie (DOMYŚLNIE "
                 "POMINIĘTE), więc odbiorca powinien mieć zdefiniowane zachowanie dla braku "
                 "pola. DOSTĘP (dostępność) członka to warunek domyślny, nie reguła absolutna."
             ),
             expect="Serializator wysyła tylko oznaczone publiczne członki; sprawdzić atrybuty, właściwości i surowy komunikat.")
]


def fill() -> None:
    register(_T)
