"""k8s-pulapka-brak-limits — Kubernetes: pułapka braku requests/limits i OOMKilled

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="k8s-pulapka-brak-limits", domain="kubernetes", kind="text", difficulty=3,
             tags=["statyczna", "edge"],
             title="Kubernetes: pułapka braku requests/limits i OOMKilled",
             prompt=("Pod działa lokalnie, ale w klastrze jest wielokrotnie ubijany przez "
                     "mechanizm kontroli pamięci. Podaj dwie przyczyny wynikające z konfiguracji "
                     "zasobów kontenera (minimalne gwarancje vs twardy sufit) i wyjaśnij, dlaczego "
                     "brak zadeklarowanego minimum psuje rozmieszczanie Podów na węzłach."),
             max_tokens=1000,
             evaluator=must_have([
                 [["oomkilled", "oom"]],
                 [["limits", "limit"]],
                 [["requests", "request"]],
                 [["memory", "ram", "pamiec", "heap"]],
                 [["planowan", "scheduler", "qos", "evict", "brak miejsca"]],
             ]),
             expect="Limit memory i OOM; requests służą planowaniu. Zależnie od admission sam limit może zostać skopiowany do request. Klasa QoS zależy od CPU i pamięci wszystkich kontenerów.",
             solution=("OOMKilled może wystąpić, gdy limit memory jest za niski względem szczytu "
                       "aplikacji. Innym mechanizmem jest eviction przy presji pamięci węzła. "
                       "Requests służą schedulerowi do planowania, więc brak obu deklaracji lub "
                       "zbyt mały request może sprzyjać nadmiernemu upakowaniu. Jeśli podano limit "
                       "bez request, a admission nie określił innego request, Kubernetes kopiuje "
                       "limit do request. BestEffort oznacza brak requests i limits CPU oraz pamięci. "
                       "Przy równych dodatnich requests i limits CPU oraz memory wszystkich kontenerów "
                       "QoS jest Guaranteed, a nie BestEffort. Profiluj zużycie i diagnozuj przyczynę."))
]


def fill() -> None:
    register(_T)
