# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=olap-u-kostka-przyrostowa
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_python_dane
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
"""olap-u-kostka-przyrostowa — OLAP: odświeżanie kostki bez pełnego przebudowania (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="olap-u-kostka-przyrostowa", domain="olap", level=6, tags=["statyczna"],
             title="OLAP: odświeżanie kostki bez pełnego przebudowania (ultra hard)",
             prompt=(
                 "Kostka OLAP ma 2 mld wierszy i przebudowa trwa 6 godzin. Nowe dane dochodzą co "
                 "godzinę. Zaprojektuj odświeżanie i wskaż ryzyka spójności."
             ),
             max_tokens=1150,
             evaluator=must_have([
                 ["przyrostow", "inkremental", "incremental", "delty", "delta"],
                 ["partycj", "partycjonowanie", "zakres", "okres"],
                 ["agregacj", "preagregacj", "agregat"],
                 ["atomow", "transakcyjn", "przełącz", "przelacz", "swap", "wersjon"],
                 ["spóźnion", "spoznion", "późniejsz", "pozniejsz", "okno opóźnien", "okno opoznien"],
                 ["weryfikacj", "kontrol", "count", "suma kontrolna", "checksum"],
             ]),
             solution=(
                 "Odświeżanie PRZYROSTOWE na PARTYCJACH (np. dzień/miesiąc): dokładamy nowe "
                 "partycje i przeliczamy tylko dotknięte, a nowa wersja podmieniana jest ATOMOWO "
                 "(swap/transakcja) — bez 6-godzinnego okna. Preagregacje też aktualizujemy "
                 "przyrostowo. Ryzyka: dane spóźnione trafiają do już opublikowanych partycji "
                 "(potrzebne okno opóźnienia i okresowe przeliczanie), a rozjazd agregatów z "
                 "detalem trzeba łapać kontrolami (count/suma kontrolna) po każdej partii."
             ),
             expect="""Partycje + atomowy swap + okno na spóźnione + kontrole count/checksum.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: przyrostow, inkremental, incremental, delty, delta, agregacj, preagregacj, agregat.""")
]


def fill() -> None:
    register(_T)
