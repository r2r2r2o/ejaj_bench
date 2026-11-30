# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pl-v-imieslowy-okolicznikowy
# verifier_kind=rubric_judge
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
"""pl-v-imieslowy-okolicznikowy — Polski: imiesłowowy równoważnik zdania (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="pl-v-imieslowy-okolicznikowy", domain="polski", level=5, tags=["statyczna"],
             title="Polski: imiesłowowy równoważnik zdania (very hard)",
             prompt=(
                 "Zdanie „Idąc do sklepu, zaczęło padać” jest błędne. Wyjaśnij dlaczego i jak je "
                 "poprawić."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["wspólny podmiot", "wspolny podmiot", "ten sam podmiot", "podmiot"],
                 ["zaczęło padać", "padać"],
                 ["nie ma wykonawcy", "brak wykonawcy", "nie wiadomo kto", "bezosobow"],
                 ["gdy szedłem", "kiedy szedłem", "kiedy szedlem", "szedłem do sklepu"],
                 ["imiesłów", "imieslow", "równoważnik", "rownowaznik"],
             ]),
             solution=(
                 "Imiesłowowy równoważnik zdania wymaga WSPÓLNEGO PODMIOTU dla obu części. W "
                 "„Idąc do sklepu, zaczęło padać” zdanie nadrzędne jest BEZOSOBIOWE — nie ma "
                 "wykonawcy, więc nie wiadomo, kto idzie. Poprawka: dodać podmiot i zbudować "
                 "zdanie złożone: „GDY SZEDŁEM do sklepu, zaczęło padać” albo „Idąc do sklepu, "
                 "zauważyłem, że zaczęło padać”. Reguła: imiesłów musi mieć tego samego "
                 "wykonawcę co zdanie główne."
             ),
             expect="""Brak wspólnego podmiotu (zdanie bezosobowe „zaczęło padać”); popraw przez zdanie złożone.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: gdy szedłem, kiedy szedłem, kiedy szedlem, szedłem do sklepu, imiesłów, imieslow, równoważnik, rownowaznik.""")
]


def fill() -> None:
    register(_T)
