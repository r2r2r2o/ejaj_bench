"""gcp-h-alert-budzetowy-nie-wylacza — GCP: alert budżetowy nie zatrzymał kosztów (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="gcp-h-alert-budzetowy-nie-wylacza", domain="gcp",
             difficulty=3, tags=["edge", "statyczna"],
             title="GCP: alert budżetowy nie zatrzymał kosztów (H)",
             prompt=(
                 "W projekcie GCP ustawiono budżet 100 USD z alertem na 50% i 100%. Po miesiącu "
                 "rachunek wyniósł 4000 USD, choć oba alerty przyszły. Zespół uważa, że "
                 "„limit nie zadziałał”. Wyjaśnij, czym naprawdę jest budżet w GCP i co trzeba "
                 "dołożyć, żeby ograniczyć wydatki maszynowo."
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["budżet", "budzet", "budget", "monitoruj", "powiadomi"],
                 ["nie zatrzymuje", "nie zatrzymuja", "nie wstrzymuje", "nie blokuje", "nie jest limit",
                  "nie limit"],
                 ["pub/sub", "pubsub", "cloud function", "funkcj", "skrypt"],
                 ["wyłącz", "wylacz", "zatrzyma", "zatrzymaj", "wyłączy", "wylaczy", "api"],
                 ["quota", "limit przydziału", "przydział", "przydzialu", "limity"],
             ]),
             solution=(
                 "Budżet w GCP to narzędzie MONITOROWANIA i powiadamiania: alert wysyła e-mail, "
                 "a gdy przekroczy progi, może też opublikować wiadomość, ale sam NIE ZATRZYMUJE "
                 "wydatków — nie jest limitem, mimo że w interfejsie wygląda jak suwak. Rachunek "
                 "urósł, bo nikt nie odebrał alertu: przyszły jak zamówione. Żeby zadziałało "
                 "maszynowo, trzeba dołożyć mechanizm egzekwujący: (1) budżet z powiadomieniem "
                 "PUB/SUB, (2) CLOUD FUNCTION (albo inny SKRYPT w Cloud Run) uruchamiana na ten "
                 "komunikat, która WYŁĄCZY zasoby przez API (wyłączenie rozliczeń na projekcie "
                 "albo zatrzymanie maszyn i klastrów), oraz (3) twarde LIMITY PRZYDZIAŁU "
                 "(QUOTA, quotas) na liczbę rdzeni, GPU i dysków — jedyne, co fizycznie "
                 "uniemożliwia przekroczenie, bo nowe zasoby po prostu nie powstaną. Sam alert "
                 "działa tylko wtedy, gdy ktoś go czyta; przy 4000 USD problemem było to, że "
                 "nikt nie miał procedury reakcji. Dodatkowo warto włączyć etykietowanie "
                 "i budżety per etykieta, żeby wiedzieć, CO te pieniądze wydawało."
             ),
             expect="Budżet tylko powiadamia; egzekwowanie wymaga Pub/Sub + Cloud Function i quot.")
]


def fill() -> None:
    register(_T)
