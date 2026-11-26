"""crypto-h-losowosc-klucza — Kryptografia: klucz wygenerowany generatorem, który da się przewidzieć

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="crypto-h-losowosc-klucza", domain="kryptografia", difficulty=3,
             tags=["edge", "statyczna"],
             title="Kryptografia: klucz wygenerowany generatorem, który da się przewidzieć",
             prompt=(
                 "Klucz sesji był generowany funkcją dostępną w standardowej bibliotece języka, "
                 "a mimo to daje się odtworzyć. Wyjaśnij, jak to możliwe, i czym różnią się dwa "
                 "rodzaje generatorów."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["przewidywaln", "deterministyczn", "ziarn", "ziarno", "seed", "ten sam ciąg", "ten sam ciag"],
                 ["kryptograficzn", "bezpieczn", "siln", "cryptographic", "csprng", "szyfrow"],
                 ["statystyczn", "symulacj", "losow", "rozkład", "rozklad", "tabela"],
                 ["entropi", "źródł", "zrodl", "systemow", "sprzętow", "sprzetow", "urządzen", "urzadzen"],
             ]),
             solution=(
                 "Są dwa rodzaje generatorów. Zwykły generator LICZB LOSOWYCH dba tylko o to, "
                 "żeby ciąg wyglądał STATYSTYCZNIE dobrze — jest DETERMINISTYCZNY i po znajomości "
                 "ZIARNA (albo stanu wewnętrznego) daje TEN SAM CIĄG, więc klucz da się "
                 "PRZEWIDZIEĆ. Kryptograficznie bezpieczny generator dodatkowo zakłada, że nie da "
                 "się odróżnić wyjścia od losowego bez znajomości stanu, i czerpie ENTROPię z "
                 "ŹRÓDŁA systemowego. Reguła: każdy klucz, sól, nonce i identyfikator sesji "
                 "pochodzi wyłącznie z generatora KRYPTOGRAFICZNIE BEZPIECZNEGO; zwykły nadaje "
                 "się do symulacji, gier i rozkładania obciążenia, nigdy do tajemnic."
             ),
             expect="Zwykły generator jest deterministyczny i przewidywalny ze znanym ziarnem; klucze z generatora kryptograficznego.")
]


def fill() -> None:
    register(_T)
