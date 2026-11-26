"""pbi-model-gwiazda — Power BI: model gwiazdy i relacje

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key="pbi-model-gwiazda", domain="powerbi", kind="text", difficulty=2,
             tags=["statyczna"],
             title="Power BI: model gwiazdy i relacje",
             prompt=("Wyjaśnij, dlaczego w Power BI zaleca się schemat z centralną tabelą zdarzeń "
                     "i otaczającymi ją tabelami opisowymi, zamiast jednej szerokiej tabeli. Jak "
                     "ustawić powiązania między nimi, żeby filtr tabeli opisowej działał na "
                     "zdarzenia? Podaj nazwę zalecanego schematu i typ kardynalności."),
             max_tokens=1000,
             # F0517: filtr płynie wymiar→fakt; odwrócona strzałka to błąd.
             evaluator=reject_specific_claim(must_have([
                 [["gwiazd", "star"]],
                 [["fakt", "fakty"]],
                 [["wymiar", "dimension"]],
                 [["relacj", "relationship"]],
                 [["jeden do wielu", "1:n", "kierunek", "single"]],
             ]), ["od faktu do wymiaru", "od wiele do", "wiele do 1", "wiele do jeden",
                   "fakt filtruje wymiar", "filtr płynie od faktu", "filtr plynie od faktu",
                   "od strony wiele do jeden"]),
             expect="Model gwiazdy: tabela faktów z kluczami obcymi + wymiary opisowe. Mniejszy "
                    "rozmiar (brak duplikacji), prostsze DAX i lepsza kompresja. Relacje: wymiar "
                    "(1) → fakt (wiele), kierunek filtrowania jednokierunkowy, wymiary po stronie "
                    "„1”, fakty po „wiele”.",
             solution="Gwiazda: fakty (klucze + miary) i wymiary (atrybuty). Mniej duplikacji, "
                      "lepsza kompresja, prostszy DAX. Relacja jeden do wielu: wymiar po stronie "
                      "1, fakt po stronie wiele; kierunek filtrowania single (od wymiaru do faktu).")
]


def fill() -> None:
    register(_T)
