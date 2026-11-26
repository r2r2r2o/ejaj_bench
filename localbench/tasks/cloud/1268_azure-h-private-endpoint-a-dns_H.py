"""azure-h-private-endpoint-a-dns — Azure: private endpoint jest, a ruch idzie publicznie (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="azure-h-private-endpoint-a-dns", domain="azure",
             difficulty=3, tags=["edge", "statyczna"],
             title="Azure: private endpoint jest, a ruch idzie publicznie (H)",
             prompt=(
                 "Zespół utworzył prywatny punkt końcowy do konta Storage i wyłączył dostęp "
                 "publiczny. Aplikacja w tej samej sieci wirtualnej nadal łączy się z adresem "
                 "publicznym i dostaje odmowę dostępu. Test z maszyny w podsieci pokazuje, że "
                 "nazwa rozwiązuje się na adres publiczny. Co jest niekompletne?"
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["stref", "stre", "zone", "dns"],
                 ["prywatn", "private", "link privat"],
                 ["rozwiąz", "rozwiaz", "resolve", "nazw", "rekord"],
                 ["nie ma wpisu", "brak wpisu", "nie dodano", "nie podłączon", "nie podlaczon",
                  "nie jest podłączon"],
                 ["przechodz", "przekierow", "przekieruj", "wewnętrzn", "wewnetrzn"],
             ]),
             solution=(
                 "Brakuje części DNS-owej. Prywatny punkt końcowy tworzy kartę sieciową w "
                 "podsieci, ale sam z siebie NIE zmienia tego, na jaki adres rozwiązuje się "
                 "nazwa usługi. Potrzebna jest STREFA DNS (prywatna strefa `privatelink.*`) "
                 "podłączona do sieci wirtualnej, w której znajduje się wpis typu A/AAAA dla "
                 "nazwy konta — bez niej nazwa nadal ROZWIĄZUJE się na adres publiczny, a "
                 "takie połączenie jest odrzucane, bo dostęp publiczny wyłączono. Poprawne "
                 "warianty: (1) strefa PRYWATNA zarządzana przez Azure z REKORDEM wskazującym "
                 "adres punktu końcowego i podłączona (link) do każdej sieci, z której "
                 "aplikacja się łączy — także do sieci huba i sieci lokalnej przez DNS "
                 "przekazywany (forwarder); (2) własny serwer DNS z wpisem warunkowym "
                 "PRZEKIEROWUJĄCYM zapytania do usługi. Typowe przeoczenia: strefa istnieje, "
                 "ale nie jest PODŁĄCZONA do sieci aplikacji; strefa jest, ale wpisu NIE "
                 "DODANO; albo aplikacja używa nazwy z sufiksem, którego strefa nie obejmuje "
                 "(np. `blob.core.windows.net` vs punkt końcowy w innym regionie). Sprawdzenie: "
                 "`nslookup` z maszyny w podsieci musi zwracać adres 10.x z puli prywatnej, a "
                 "nie publiczny."
             ),
             expect="Prywatny punkt końcowy wymaga strefy DNS z rekordem i podłączenia (link) do "
                    "sieci; bez tego nazwa rozwiązuje się publicznie.")
]


def fill() -> None:
    register(_T)
