# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=soap-u-migracja-na-rest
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
"""soap-u-migracja-na-rest — SOAP: zastąpienie usługi nowym interfejsem przy sześciu odbiorcach

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="soap-u-migracja-na-rest", domain="soap", level=6,
             tags=["statyczna"],
             title="SOAP: zastąpienie usługi nowym interfejsem przy sześciu odbiorcach",
             prompt=(
                 "Firma chce zastąpić starą usługę nowocześniejszym interfejsem, ale sześć "
                 "systemów nadal korzysta z obecnego. Opisz plan przejścia i wskaż, co w takiej "
                 "zmianie sprawia najwięcej problemów."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["rest", "json", "http", "zasob", "zasoby", "styl"],
                 ["zgodnośc", "zgodnosc", "okres przejściow", "okres przejsciow", "równolegle", "rownolegle", "warstw"],
                 ["kontrakt", "umow", "opis", "specyfikacj", "schema", "schemat"],
                 ["wyjątk", "wyjatk", "błąd", "blad", "kod", "status", "obslug"],
                 ["nie da się", "nie da sie", "transakcj", "ograniczen", "koszt", "kosztow"],
             ]),
             solution=(
                 "Plan: (1) nowy interfejs wystawić RÓWNOLEGLE obok starego, nie zamiast; (2) "
                 "zdefiniować KONTRAKT/SPECYFIKACJĘ nowego stylu (REST, JSON, ZASOBY, metody "
                 "HTTP) i utrzymywać ZGODNOŚĆ ze starym przez cały OKRES PRZEJŚCIOWY — najlepiej "
                 "przez WARSTWĘ pośrednią, która tłumaczy jedno na drugie; (3) przenosić "
                 "odbiorców pojedynczo, z telemetrią użycia starych operacji; (4) uzgodnić "
                 "jednolite mapowanie BŁĘDÓW (KODY i STATUSY), bo dotychczasowe WYJĄTKI nie mają "
                 "odpowiednika w nowym stylu; (5) wyłączyć stare po potwierdzeniu, że nikt nie "
                 "woła. Najwięcej problemów: (a) różnice semantyki — operacja biznesowa nie zawsze "
                 "jest ZASOBEM, a część operacji jest TRANSACYJNA i nie da się jej rozbić na "
                 "pojedyncze wywołania bez zmiany zachowania; (b) OGRANICZENIA wydajności i koszt "
                 "utrzymywania dwóch światów; (c) odbiorca, którego nie da się zmienić w terminie, "
                 "przedłuża całość; (d) ukryte zależności — ktoś czyta format komunikatów wprost. "
                 "Wniosek: sukces zależy od mapowania semantyki i telemetrii, nie od wyboru stylu."
             ),
             expect="""Równoległe wystawienie, kontrakt i zgodność, mapowanie błędów, telemetria; trudna semantyka transakcyjna i koszt dwóch światów.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: rest, json, http, zasob, zasoby, styl, wyjątk, wyjatk, błąd, blad, kod, status, obslug.""")
]


def fill() -> None:
    register(_T)
