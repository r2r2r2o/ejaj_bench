# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=soap-pulapka-document-literal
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""soap-pulapka-document-literal — SOAP: pułapka document/literal vs rpc/encoded

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="soap-pulapka-document-literal", domain="soap", kind="text", level=4,
             tags=["statyczna", "edge"],
             title="SOAP: pułapka document/literal vs rpc/encoded",
             prompt=("W SOAP istnieją dwa style opisu operacji: jeden opisuje cały dokument "
                     "komunikatu, drugi koduje wywołanie metody wraz z parametrami. Wyjaśnij "
                     "różnicę i powiedz, dlaczego współczesne usługi używają niemal wyłącznie "
                     "pierwszego stylu. Podaj nazwy obu stylów oraz wskaż rolę schematu i "
                     "standardu zgodności."),
             max_tokens=550,
             # Dobicie 2026-11-24: luźne tokeny (document/rpc/ws-i/xsd) dawały
             # promptowi 4/4. Grupy to frazy ze wzorca, nieobecne w pytaniu.
             evaluator=must_have([
                 [["document opisuje", "opisuje dokument", "opisuje cały dokument",
                   "opis dokumentu", "styl document"]],
                 [["rpc modeluje", "modeluje operacj", "operację i parametry",
                   "operacje i parametry", "model operacji"]],
                 [["schematu xsd", "schemat xsd", "korzysta ze schematu",
                   "ze schematu", "dokładnie schemą", "dokladnie schema"]],
                 [["encoded nie spełnia", "encoded nie spelnia",
                   "nie spełnia ograniczenia", "nie spelnia ograniczenia",
                   "odrzucane przez ws-i", "zabronione przez ws-i",
                   "nie utożsamiać", "nie utozsamiac",
                   "nie należy utożsamiać", "rpc z encoded"]],
             ]),
             expect="`document/literal` opisuje ciało dokładnie schemą XSD i jest zgodne z WS-I, "
                    "więc działa między platformami. `rpc/encoded` koduje typy w samym XML-u według "
                    "reguł SOAP (xsi:type), co daje problemy z interoperacyjnością i jest zabronione "
                    "przez WS-I Basic Profile.",
             solution="document/literal: ciało zgodne ze schemą XSD, styl zalecany przez WS-I, "
                      "najlepsza interoperacyjność. rpc/encoded: typy kodowane w XML (xsi:type) według "
                      "reguł SOAP 1.1, utrudnia integrację i jest odrzucane przez WS-I Basic Profile.")
]


def fill() -> None:
    register(_T)
