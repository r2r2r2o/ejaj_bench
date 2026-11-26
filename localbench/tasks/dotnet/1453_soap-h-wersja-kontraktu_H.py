"""soap-h-wersja-kontraktu — SOAP: po aktualizacji opisu usługi klient przestał się kompilować

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="soap-h-wersja-kontraktu", domain="soap", difficulty=3,
             tags=["edge", "statyczna"],
             title="SOAP: po aktualizacji opisu usługi klient przestał się kompilować",
             prompt=(
                 "Dostawca opublikował nową wersję definicji usługi; po ponownym utworzeniu kodu "
                 "klienta projekt przestał się kompilować w miejscach, gdzie używał starych nazw. "
                 "Wyjaśnij, jak traktować taką definicję i jak ograniczyć skutki zmian."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["kontrakt", "opis", "wsdl", "schemat", "interfejs", "umow", "publiczn"],
                 ["generowan", "wygener", "narzędzi", "klas", "szkielet"],
                 ["niekompatybiln", "zerwanie", "wstecz", "zgodnośc", "zgodnosc"],
                 ["warstw", "oddziel", "adapter", "mapowan", "izolacj"],
             ]),
             solution=(
                 "OPIS usługi (kontrakt) jest publiczną UMOWĄ i jego zmiany są zmianami "
                 "INTERFEJSU. Wygenerowane klasy są tylko NARZĘDZIEM — regeneracja po zmianie "
                 "przynosi nowe nazwy i typy, więc kod, który się do nich odwoływał, przestaje "
                 "się kompilować. Ograniczenie skutków: (1) traktować kontrakt jako wersjonowany "
                 "i pytać dostawcę o ZGODNOŚĆ WSTECZ; (2) nie używać wygenerowanych klas w całej "
                 "aplikacji — ODDZIELIĆ je WARSTWĄ ADAPTERA z własnym modelem i MAPOWANIEM, "
                 "wtedy zmiana kontraktu dotyka jednego miejsca; (3) generować kod z przypiętej "
                 "wersji opisu wersjonowanej w repozytorium, a nie „zawsze najnowszej”; (4) "
                 "mieć testy kontraktowe. Wniosek: generowanie oszczędza pisanie, ale nie zwalnia "
                 "z izolacji."
             ),
             expect="Kontrakt to publiczna umowa, wygenerowane klasy tylko narzędziem; warstwa adaptera i przypięta wersja opisu.")
]


def fill() -> None:
    register(_T)
