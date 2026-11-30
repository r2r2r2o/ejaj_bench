# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=en-u-cohesion-devices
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
"""en-u-cohesion-devices — English: cohesion between paragraphs (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="en-u-cohesion-devices", domain="angielski", level=6, tags=["statyczna"],
             title="English: cohesion between paragraphs (ultra hard)",
             prompt=(
                 "Masz trzy akapity: problem, analiza, rekomendacja. Jak połączyć je spójnie "
                 "i jakich błędów unikać?"
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["connector", "łącznik", "lacznik", "however", "therefore", "moreover", "furthermore"],
                 ["referencj", "odniesien", "this", "these", "such", "zaimek wskazuj"],
                 ["temat", "theme", "rema", "rheme", "topic sentence", "zdanie tematu"],
                 ["powtórzen", "powtorzen", "leksykaln", "synonim", "parafraz"],
                 ["logicz", "logiczn", "związek", "zwiazek", "zależnoś", "zaleznosc"],
                 ["nie zaczynaj", "unika", "unikaj", "nie nadużywaj", "przesad"],
             ]),
             solution=(
                 "Spójność buduje się warstwami: CONNECTORS między zdaniami i akapitami "
                 "(`however`, `therefore`, `moreover`, `furthermore`), które pokazują LOGICZNY "
                 "ZWIĄZEK, oraz REFERENCJA zaimkowa (`this`, `these`, `such`) odsyłająca do "
                 "pojęcia z poprzedniego akapitu. Każdy akapit powinien mieć ZDANIE TEMATU "
                 "(topic sentence), a przejścia opierać na TEMACIE i REMACIE — koniec jednego "
                 "akapitu zapowiada początek następnego. Pomaga też SPÓJNOŚĆ LEKSYKALNA "
                 "(powtórzenia kluczowych terminów i SYNONIMY/parafraza). Błąd: nie zaczynaj "
                 "każdego akapitu tym samym łącznikiem i nie nadużywaj ich — nadmiar przesadza "
                 "i zaciera treść."
             ),
             expect="""Connectors + referencja zaimkowa + topic sentence + spójność leksykalna; nie przesadzać.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: logicz, logiczn, związek, zwiazek, zależnoś, zaleznosc.""")
]


def fill() -> None:
    register(_T)
