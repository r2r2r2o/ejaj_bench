# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=debug-u-pamiec-rosnaca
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
"""debug-u-pamiec-rosnaca — Debug: pamięć rośnie i nie wraca (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="debug-u-pamiec-rosnaca", domain="debug", level=6, tags=["statyczna"],
             title="Debug: pamięć rośnie i nie wraca (ultra hard)",
             prompt=(
                 "Usługa po kilku godzinach zjada całą pamięć i trzeba ją restartować. "
                 "Zaprojektuj diagnozę i wskaż typowe przyczyny."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["wyciek", "leak", "nie zwalnia", "nie jest zwalnian", "trzyma referencj"],
                 ["cache", "kesz", "słownik rośnie", "slownik rosnie", "bez limitu", "ttl", "lru"],
                 ["handler", "subskrypcj", "event", "listener", "nie odpięt", "nie odpiet", "rejestracj"],
                 ["zrzut", "heap", "dump", "tracemalloc", "profil", "snapshot", "analiz"],
                 ["globaln", "static", "singleton", "statyczn", "czas życia", "czas zycia"],
                 ["restart", "maskuje", "objaw", "nie rozwiąz", "nie rozwiaz"],
             ]),
             solution=(
                 "Restart maskuje OBJAW, nie rozwiązuje problemu. Diagnoza: porównać ZRZUTY sterty "
                 "(heap dump/snapshot) w odstępach — co przyrosło, to WYCIEK. Typowe przyczyny: "
                 "CACHE/słownik rosnący BEZ LIMITU i TTL, SUBSCKRYPCJE i handlery, których nikt nie "
                 "odpina, oraz obiekty trzymane w polach STATYCZNYCH/singletonach przez cały CZAS "
                 "ŻYCIA procesu. Rozwiązanie zależy od przyczyny: LRU/TTL dla cache, odpinanie "
                 "listenerów, słabe referencje — ale najpierw trzeba zmierzyć, a nie zgadywać."
             ),
             expect="""Heap dumpy porównawcze; cache bez TTL, nieodpięte handlery, pola statyczne.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: wyciek, leak, nie zwalnia, nie jest zwalnian, trzyma referencj, restart, maskuje, objaw, nie rozwiąz, nie rozwiaz.""")
]


def fill() -> None:
    register(_T)
