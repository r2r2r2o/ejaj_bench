# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=android-v-pamiec-obrazow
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
"""android-v-pamiec-obrazow — Android: galeria zdjęć wywraca aplikację

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="android-v-pamiec-obrazow", domain="android", level=5,
             tags=["statyczna"],
             title="Android: galeria zdjęć wywraca aplikację",
             prompt=(
                 "Lista miniaturek działa, ale po przewinięciu kilkudziesięciu zdjęć aplikacja "
                 "kończy się błędem braku pamięci. Wyjaśnij, co pochłania pamięć i jak temu zaradzić."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["bitmap", "mapa bitow", "bitmapa"],
                 ["pełn", "pełnej rozdzielczo", "oryginaln", "oryginaln", "nie skalow"],
                 ["recykl", "recyclerview", "ponown", "reuse", "viewholder"],
                 ["skal", "próbkow", "probkow", "inssample", "podpróbkow", "inSampleSize"],
                 ["cache", "lru", "bufor", "pamięć podręczn"],
             ]),
             solution=(
                 "Każde zdjęcie jest dekodowane do PEŁNEJ rozdzielczości jako BITMAP, a kilka "
                 "takich map bitowych wyczerpuje stertę — zwłaszcza że widoki są PRZEWIJANE, ale "
                 "bitmapy zostają. Poprawnie: (1) SKALOWAĆ przy dekodowaniu przez próbkowanie "
                 "(INSAMPLESIZE), licząc rozmiar docelowy z wymiarów widoku; (2) odzyskiwać "
                 "widoki przez RECYCLING/VIEWHOLDER, żeby nie trzymać bitmap dla niewidocznych "
                 "elementów; (3) trzymać obrazy w CACHE typu LRU o ograniczonym rozmiarze."
             ),
             expect="Pełne bitmapy bez próbkowania; inSampleSize, recykling widoków, cache LRU.")
]


def fill() -> None:
    register(_T)
