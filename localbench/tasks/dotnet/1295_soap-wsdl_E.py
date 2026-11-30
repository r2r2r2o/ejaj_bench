# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=soap-wsdl
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=infra_chmura_devops
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""soap-wsdl — SOAP: WSDL i generowanie klienta

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="soap-wsdl", domain="soap", kind="text", level=2,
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
