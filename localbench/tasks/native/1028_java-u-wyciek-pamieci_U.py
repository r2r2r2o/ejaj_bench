# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=java-u-wyciek-pamieci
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
"""java-u-wyciek-pamieci — Java: pamięć rośnie mimo poprawnego zwalniania obiektów

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="java-u-wyciek-pamieci", domain="java", level=6,
             title="Java: pamięć rośnie mimo poprawnego zwalniania obiektów",
             prompt=(
                 "Usługa po kilku dniach pracy kończy się brakiem pamięci, choć nie ma "
                 "nieskończonych kolekcji w kodzie żądań. Opisz metodę znalezienia przyczyny "
                 "i trzy wzorce, które najczęściej ją powodują."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["zrzut", "heap dump", "dump", "zrzut sterty", "analiz", "profil"],
                 ["śmieci", "smieci", "garbage", "gc", "odśmiec", "odsmiec", "sterta", "heap"],
                 ["statyczn", "singleton", "mapa", "cache", "pamięc podręczn", "pamiec podreczn", "statycznej"],
                 ["nasłuchiwacz", "nasluchiwacz", "listener", "subskrypcj", "obserwator", "callback", "rejestr"],
                 ["wątek", "threadlocal", "pula", "statyczny", "statyczne", "kontekst"],
             ]),
             solution=(
                 "Najpierw DOWÓD, nie domysł: ZRZUT STERTY w momencie problemu i analiza, co "
                 "trzyma najwięcej PAMIĘCI i przez kogo jest OSIĄGALNE — narzędzie pokazuje "
                 "ścieżkę od korzenia przez ŚMIECI po obiekt. Trzy klasyczne wzorce: (1) "
                 "STATYCZNA MAPA jako CACHE bez ograniczenia rozmiaru i bez wygasania — rośnie "
                 "w nieskończoność; (2) NASŁUCHIWACZE i SUBKRYPCJE, których nikt nie WYREJESTROWUJE, "
                 "więc obiekt źródłowy trzyma wszystkie obiekty pośrednie; (3) WĄTKI i ich "
                 "lokalne konteksty — pula wątków żyje dłużej niż żądanie, a dane w kontekście "
                 "wątku nie są czyszczone. Dodatkowo: klasa ładująca w kontenerze potrafi trzymać "
                 "cały kontekst aplikacji. Naprawa to ograniczona pamięć podręczna z wygasaniem, "
                 "jawne wyrejestrowanie i czyszczenie kontekstu w finally."
             ),
             expect="""Zrzut sterty jako dowód; statyczna mapa bez limitu, niezdejmowane nasłuchiwacze, kontekst wątku.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: śmieci, smieci, garbage, gc, odśmiec, odsmiec, sterta, heap.""")
]


def fill() -> None:
    register(_T)
