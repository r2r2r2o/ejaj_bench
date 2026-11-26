"""k8s-v-siec-miedzy-uslugami — Kubernetes: po włączeniu zasad sieci usługi przestały się widzieć

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="k8s-v-siec-miedzy-uslugami", domain="kubernetes", difficulty=4,
             tags=["statyczna"],
             title="Kubernetes: po włączeniu zasad sieci usługi przestały się widzieć",
             prompt=(
                 "Po wdrożeniu zasad ruchu sieciowego część usług przestała się nawzajem "
                 "osiągać, a inne działają. Wyjaśnij model tych zasad i jak je wdrażać bez "
                 "zrywania komunikacji."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["domyśln", "domysln", "wszystko dozwolon", "wszystko dozwolon", "brak zasad", "otwart"],
                 ["odmow", "blokuj", "deny", "zezwolen", "allow", "wymienion", "jawnie"],
                 ["wybór", "wybor", "etykiet", "label", "kierunek", "ruch przychodz", "wychodz", "wychodz"],
                 ["obserwacj", "audyt", "tryb", "log", "najpierw", "etap", "stopniow", "stopniow"],
             ]),
             solution=("Bez wybierającej polityki Pod jest domyślnie nieizolowany. NetworkPolicy "
                       "wybiera Pody etykietami i izoluje oddzielnie kierunek ingress lub egress; "
                       "zezwolenia z kilku polityk się sumują. Zezwól na wymagane połączenia po obu "
                       "stronach, w tym DNS. Odpowiedzi na dozwolone połączenia są dozwolone automatycznie, "
                       "a standardowa NetworkPolicy dopuszcza ruch między Podem i jego węzłem, więc "
                       "sondy lokalnego kubeleta nie wymagają osobnej reguły. Rozszerzenia CNI mogą "
                       "działać inaczej. Najpierw obserwacja przepływów, potem zmiany etapami."),
             expect="Izolacja kierunkowa i suma zezwoleń; DNS i inicjowanie połączeń, odpowiedzi i ruch własnego węzła mają wyjątki; wdrażać etapami.")
]


def fill() -> None:
    register(_T)
