# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=java-v-pauzy-zbieracza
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
"""java-v-pauzy-zbieracza — Java: aplikacja zamarza na sekundy co jakiś czas

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="java-v-pauzy-zbieracza", domain="java", level=5,
             title="Java: aplikacja zamarza na sekundy co jakiś czas",
             prompt=(
                 "Usługa przetwarza dużo krótkich żądań i co kilkadziesiąt sekund notuje "
                 "wielosekundowe zatrzymanie wszystkich wątków. Wyjaśnij przyczynę i jak "
                 "ograniczyć te pauzy."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["pauz", "stop the world", "zatrzyman", "wstrzyman", "przestój", "przestoj"],
                 ["młod", "mlod", "young", "stary", "old", "promocj", "kolektor", "zbieracz"],
                 ["sterta", "heap", "rozmiar", "za mał", "za mal", "próg", "prog"],
                 ["alokacj", "śmieci", "smieci", "garbage", "obiektów na sekund", "obiektow na sekund"],
                 ["kolektor", "g1", "zgc", "shenandoah", "równoległ", "rownolegl", "przyrostow"],
             ]),
             solution=(
                 "To PAUZA zbieracza (stop-the-world): przy pełnym STARYM pokoleniu kolektor musi "
                 "zatrzymać wątki aplikacji. Dwie typowe przyczyny: STERTA jest ZA MAŁA, więc "
                 "obiekty szybko awansują do starego pokolenia (PROMOCJA), oraz aplikacja tworzy "
                 "tak dużo ŚMIECI, że MŁODE pokolenie przepełnia się natychmiast. Środki: zwiększyć "
                 "STERTĘ i młode pokolenie, zmniejszyć ALOKACJE w gorącej ścieżce (ponowne użycie "
                 "buforów, unikanie kopii), oraz wybrać KOLEKTOR projektowany pod krótkie pauzy "
                 "(G1 z celem czasowym, ZGC albo Shenandoah, gdzie część pracy idzie "
                 "RÓWNOLEGLE z aplikacją)."
             ),
             expect="Stop-the-world przy pełnym starym pokoleniu; większa sterta, mniej alokacji, kolektor niskich pauz.")
]


def fill() -> None:
    register(_T)
