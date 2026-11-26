"""soap-wsdl — SOAP: WSDL i generowanie klienta

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="soap-wsdl", domain="soap", kind="text", difficulty=2,
             tags=["statyczna"],
             title="SOAP: WSDL i generowanie klienta",
             prompt=("Do czego służy plik opisujący usługę SOAP (kontrakt XML)? Jak w .NET "
                     "wygenerować z niego klasę klienta (podaj narzędzie) i co się dzieje po stronie "
                     "klienta, gdy usługa zmieni ten opis w sposób niezgodny wstecznie?"),
             max_tokens=900,
             evaluator=must_have([
                 [["wsdl"]],
                 [["kontrakt", "contract", "opis", "interfejs", "schema", "xsd"]],
                 [["svcutil", "add service reference", "dotnet-svcutil", "wsdl.exe", "generuj"]],
                 [["zgodnosc", "kompatybiln", "regeneracj", "ponown", "zlam", "breaking"]],
             ]),
             expect="WSDL to opis kontraktu: operacje, typy (XSD), adresy (binding/port). "
                    "Klienta generuje się przez `dotnet-svcutil` albo „Add Service Reference” w Visual "
                    "Studio (starsze: wsdl.exe). Zmiana kontraktu wymaga regeneracji proxy — inaczej "
                    "klient się rozjedzie (breaking change).",
             solution="WSDL opisuje kontrakt usługi: operacje, typy XSD, bindingi i adresy. "
                      "Klienta generujesz przez dotnet-svcutil (albo Add Service Reference / wsdl.exe). "
                      "Po zmianie kontraktu trzeba proxy zregenerować, bo inaczej wystąpi breaking change.")
]


def fill() -> None:
    register(_T)
