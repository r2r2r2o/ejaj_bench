# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=tool-v-docker-kontekst-budowania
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
"""tool-v-docker-kontekst-budowania — Narzędzia: kontekst budowania i jego rozmiar

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="tool-v-docker-kontekst-budowania", domain="narzedzia", level=5,
             title="Narzędzia: kontekst budowania i jego rozmiar",
             prompt=(
                 "Budowanie obrazu trwa długo jeszcze przed wykonaniem pierwszej instrukcji, a ilość "
                 "danych przekazywanych do budowania idzie w setki megabajtów. Wyjaśnij i popraw."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["kontekst", "context", "wysyłan"],
                 ["wielk", "rozmiar", "megabajt", "mb"],
                 ["ignore", "pomiń", "wyklucz"],
                 ["daemon", "klient", "zdaln", "wysyła"],
                 ["tylko potrzebn", "ogranicz", "zawęzi"],
             ]),
             solution=(
                 "Klient wysyła do demona CAŁY KONTEKST budowania, czyli katalog wraz z "
                 "podkatalogami, jeszcze zanim cokolwiek się wykona — przy dużym katalogu z danymi "
                 "i artefaktami to setki megabajtów i realny czas. Do tego ROZMIAR kontekstu "
                 "powoduje, że każda zmiana unieważnia pamięć podręczną. Poprawka: plik ignorujący "
                 "wyklucza zbędne katalogi (dane, artefakty, repozytorium), a sam kontekst "
                 "OGRANICZA się do katalogu z potrzebnymi plikami — im mniejszy, tym szybciej i "
                 "stabilniej. Warto też jawnie wskazać kontekst zamiast budować z katalogu "
                 "nadrzędnego."
             ),
             expect="""Kontekst wysyłany w całości; ignorowanie i zawężenie katalogu.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: wielk, rozmiar, megabajt, mb, ignore, pomiń, wyklucz, tylko potrzebn, ogranicz, zawęzi.""")
]


def fill() -> None:
    register(_T)
