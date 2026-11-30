# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=llm-mit-apache
# verifier_kind=consistency
# execution_requirement=none
# capability_group=jezyk_instrukcje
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
"""llm-mit-apache — LLM: licencje modeli

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="llm-mit-apache", domain="llm", level=3, lang="pl", title="LLM: licencje modeli",
         prompt=("Czym różni się licencja Apache 2.0 od Meta Llama 3 Community License (18 kwietnia 2024) w praktyce wdrożenia komercyjnego? "
                 "Podaj dwie konkretne różnice i jedno ograniczenie Llamy."),
         max_tokens=800,
         evaluator=kw([("apache permisywna", ["permisywn", "swobodn", "bez ogranicze", "komercyjn", "patent"]),
                       ("llama klauzula", ["klauzul", "miesięczn", "miesieczn", "umow", "umowa z meta", "700 mln"]),
                       ("ograniczenie", ["użytkownik", "uzytkownik", "zakaz", "nie wolno", "marketing", "nazw"])]),
         expect=("Apache 2.0 jest permisywna i udziela licencji patentowej; nakłada też m.in. obowiązki "
                 "dotyczące zachowania licencji i informacji o prawach. Meta Llama 3 ma odrębne warunki. "
                 "Jeśli w dniu wydania wersji liczba aktywnych miesięcznie użytkowników produktów lub usług "
                 "licencjobiorcy lub podmiotów powiązanych przekroczyła 700 mln w poprzednim miesiącu "
                 "kalendarzowym, trzeba wystąpić do Meta o licencję i uzyskać zgodę przed korzystaniem. "
                 "Przy udostępnianiu stosuje się m.in. oznaczenie Built with Meta Llama 3 i zasady użycia."))
]


def fill() -> None:
    register(_T)
