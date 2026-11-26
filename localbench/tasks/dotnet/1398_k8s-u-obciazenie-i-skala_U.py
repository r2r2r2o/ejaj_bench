"""k8s-u-obciazenie-i-skala — Kubernetes: automatyczne skalowanie nie nadąża za ruchem

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="k8s-u-obciazenie-i-skala", domain="kubernetes", difficulty=5,
             tags=["statyczna"],
             title="Kubernetes: automatyczne skalowanie nie nadąża za ruchem",
             prompt=(
                 "Automatyczne skalowanie dodaje zasoby dopiero po tym, jak usługa już się "
                 "dusi, a po szczycie trzyma nadmiar przez długi czas. Opisz, jak działa pętla "
                 "sterowania i co parametrami można poprawić, a czego nie da się naprawić."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["pętl", "petl", "okres", "interwał", "interwal", "co ile", "opóźnien", "opoznien"],
                 ["procesor", "pamięc", "pamiec", "użycie", "uzycie", "metryk", "wskaźnik", "wskaznik", "sygnał", "sygnal"],
                 ["próg", "prog", "cel", "docelow", "histereza", "stabilizacj", "zapobiegaj", "oscylacj"],
                 ["rozgrzew", "start", "uruchomien", "gotowośc", "gotowosc", "minut", "sekund", "narzut"],
                 ["kolejk", "liczba oczekuj", "liczba oczekuj", "zadań w kolejce", "zadan w kolejce", "zdarzeni", "metryk własn", "metryk wlasn"],
             ]),
             solution=(
                 "Skalowanie to PĘTLA STEROWANIA: co jakiś INTERWAŁ odczytuje METRYKĘ "
                 "(najczęściej użycie PROCESORA), porównuje z PROGIEM i zmienia liczbę kopii. "
                 "Stąd dwa objawy: opóźnienie reakcji (jeden lub dwa OKRESY, zanim metryka "
                 "odzwierciedli ruch) i długie trzymanie nadmiaru (potrzebna STABILIZACJA i "
                 "HISTEREZA, żeby nie oscylować, ale to spowalnia zejście). Co da się poprawić "
                 "parametrami: krótszy interwał, niższy próg, szybsze zejście, więcej gotowych "
                 "kopii na start (minimum). Czego nie da się naprawić: (1) NARZUT ROZGRZEWANIA "
                 "— nowa kopia dojrzewa dziesiątki sekund, więc przy gwałtownym szczycie zawsze "
                 "będzie opóźnienie; (2) metryka procesora jest opóźnionym wskaźnikiem dla usług "
                 "czekających na wejście–wyjście — lepiej skalować po DŁUGOŚCI KOLEJKI albo "
                 "metryce własnej; (3) skalowanie nie pomoże, jeśli wąskim gardłem jest baza. "
                 "Wniosek: planować zapas i skalowanie wyprzedzające (harmonogram), a nie liczyć "
                 "na reakcję w sekundach."
             ),
             expect="Pętla co interwał po metryce procesora; krótszy interwał i próg, ale narzut rozgrzewania i opóźniona metryka.")
]


def fill() -> None:
    register(_T)
