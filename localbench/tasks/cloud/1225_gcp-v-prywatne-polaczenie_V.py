"""gcp-v-prywatne-polaczenie — GCP: ruch do usługi wychodzi publicznie, choć sieć ma prywatne podsieci

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="gcp-v-prywatne-polaczenie", domain="gcp", difficulty=4,
             tags=["statyczna"],
             title="GCP: ruch do usługi wychodzi publicznie, choć sieć ma prywatne podsieci",
             prompt=(
                 "Instancje bez publicznych adresów nie mogą pobrać pakietów z internetu, a "
                 "jednocześnie mają łączyć się z usługami zewnętrznymi bez wychodzenia na świat. "
                 "Wyjaśnij oba wymagania i jak je pogodzić."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["nat", "translacj", "cloud nat", "brama", "wyjści", "wyjsci", "egress"],
                 ["prywatn", "private service", "prywatne połączen", "prywatne polaczen", "peering", "punkt końcow"],
                 ["adres", "ip", "publiczn", "bez publicznego", "nie ma publiczn"],
                 ["tras", "rout", "tabel", "domyśln", "domysln", "priorytet", "brama"],
             ]),
             solution=(
                 "Instancje bez PUBLICZNEGO ADRESU IP mogą pobierać dane z internetu "
                 "przez Cloud NAT skonfigurowany dla podsieci. TRASA do internetu ma "
                 "next hop default internet gateway; Cloud NAT nie jest next hopem trasy. "
                 "Dla obsługiwanej usługi użyj PRYWATNEGO POŁĄCZENIA, na przykład "
                 "Private Service Connect, i odpowiedniego DNS. Bardziej szczegółowa "
                 "trasa wybiera cel prywatny; dopiero przy jednakowej specyficzności "
                 "stosuje się priorytet. Sprawdź też reguły firewall."
             ),
             expect="Cloud NAT i trasa do default internet gateway; prywatny endpoint dla usługi.")
]


def fill() -> None:
    register(_T)
