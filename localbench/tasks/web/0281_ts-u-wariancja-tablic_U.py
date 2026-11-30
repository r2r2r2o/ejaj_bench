# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ts-u-wariancja-tablic
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=web_api_formaty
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
"""ts-u-wariancja-tablic — TypeScript: wariancja tablic i dziura bezpieczeństwa

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ts-u-wariancja-tablic", domain="typescript", level=6,
             title="TypeScript: wariancja tablic i dziura bezpieczeństwa",
             prompt=(
                 "Dlaczego tablicę typów pochodnych można przypisać tam, gdzie oczekiwana jest "
                 "tablica typów bazowych, a mimo to zapis może być niebezpieczny? Opisz regułę "
                 "i obejście."
             ),
             max_tokens=1350,
             evaluator=must_have([
                 ["kowariancj", "covariant", "wariancj"],
                 ["mutacj", "zapis", "dodanie elementu", "push"],
                 ["unsound", "niebezpieczn", "dziur", "niespójn"],
                 ["readonly", "tylko do odczytu", "niemutowaln"],
                 ["strictfunctiontypes", "strict"],
                 ["generyk", "generic", "parametr typu"],
             ]),
             solution=(
                 "Tablica jest w TS KOWARIANCYJNA: tablicę psów wolno przypisać do tablicy zwierząt, "
                 "bo pies jest zwierzęciem. Problem w tym, że przez tę samą referencję można do niej "
                 "DODAĆ (mutacja, `push`) kota — kompilator tego nie zablokuje, a w runtime pod "
                 "typem tablicy psów siedzi kot. To świadoma dziura w systemie typów, czyli "
                 "konstrukcja UNSOUND. Obejście: przyjmować `readonly Animal[]` (tylko do odczytu), "
                 "wtedy zapisu nie ma i kowariancja jest bezpieczna. Flaga `strictFunctionTypes` "
                 "naprawia analogiczny problem dla PARAMETRÓW funkcji (kontrawariancja), ale nie dla "
                 "tablic mutowalnych — tam ochrona jest wyłącznie przez `readonly` i projektowanie "
                 "GENERYKÓW tak, by nie zapisywały do wejścia."
             ),
             expect="""Kowariancja + mutacja = unsound; readonly[] albo generyk bez zapisu.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: strictfunctiontypes, strict.""")
]


def fill() -> None:
    register(_T)
