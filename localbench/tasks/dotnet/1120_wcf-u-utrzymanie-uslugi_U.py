# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wcf-u-utrzymanie-uslugi
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_natywny_dotnet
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
"""wcf-u-utrzymanie-uslugi — WCF: usługa używana przez wiele aplikacji, brak planu rozwoju

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wcf-u-utrzymanie-uslugi", domain="wcf", level=6,
             tags=["statyczna"],
             title="WCF: usługa używana przez wiele aplikacji, brak planu rozwoju",
             prompt=(
                 "Usługa obsługuje aplikacje desktopowe, mobilne i integrację partnerską. Każda "
                 "grupa ma inne potrzeby, a każda zmiana kończy się awarią u kogoś. Opisz plan "
                 "uporządkowania i wskaż, co jest trudne."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["umow", "kontrakt", "interfejs", "opis", "wsdl"],
                 ["wersj", "now", "osobn", "równolegl", "rownolegl", "rozdziel"],
                 ["zgodnośc", "zgodnosc", "wstecz", "niekompatybiln", "okres przejściow", "okres przejsciow"],
                 ["telemetr", "metryk", "użycie", "uzycie", "któr", "ktory", "monitor", "zużycie", "zuzycie"],
                 ["wspóln", "wspoln", "warstw", "adapter", "pośredn", "posredn", "logik"],
             ]),
             solution=(
                 "Plan: (1) ustalić, że UMOWA to produkt — z WERSJONOWANIEM i jawną polityką "
                 "ZGODNOŚCI WSTECZ; (2) rozdzielić potrzeby: wspólną LOGIKĘ trzymać w jednej "
                 "WARSTWIE, a dla różnych grup wystawić osobne UMOWY (wersje) zamiast jednego "
                 "konglomeratu z opcjonalnymi polami; (3) zmiany niekompatybilne wdrażać jako "
                 "NOWĄ wersję RÓWNOLEGLE, z OKRESEM PRZEJŚCIOWYM i datą wyłączenia starej; (4) "
                 "mieć TELEMETRIĘ UŻYCIA — które operacje i wersje woła który klient; bez tego "
                 "wyłączenie jest zgadywaniem; (5) POŚREDNIA WARSTWA (ADAPTER) po stronie "
                 "odbiorców, żeby zmiany kontraktu nie rozchodziły się po całym kodzie. Trudne: "
                 "koordynacja zespołów o różnych cyklach wydawniczych; utrzymywanie kilku wersji "
                 "naraz (koszt i ryzyko rozjazdu logiki); klienci, których nie da się zmienić "
                 "(stare aplikacje desktopowe); brak telemetrii, który blokuje wygaszanie; oraz "
                 "„drobne” wyjątki w kontrakcie, które z czasem tworzą nieprzewidywalne API."
             ),
             expect="""Kontrakt jako produkt z wersjami, wspólna logika i osobne umowy, telemetria użycia, warstwa pośrednia; trudna koordynacja.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: zgodnośc, zgodnosc, wstecz, niekompatybiln, okres przejściow, okres przejsciow.""")
]


def fill() -> None:
    register(_T)
