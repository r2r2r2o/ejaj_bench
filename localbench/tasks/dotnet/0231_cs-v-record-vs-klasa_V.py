# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=cs-v-record-vs-klasa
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
"""cs-v-record-vs-klasa — C#: `record` a równość i mutowalność (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key="cs-v-record-vs-klasa", domain="csharp", level=5, tags=["statyczna"],
             title="C#: `record` a równość i mutowalność (very hard)",
             prompt=(
                 "Zamieniono klasę na `record`, ale słownik przestał działać: dwa obiekty "
                 "o tych samych danych trafiają do osobnych wpisów. Wyjaśnij."
             ),
             max_tokens=1050,
             # F0515: równość rekordu jest PŁYTKA dla pól referencyjnych —
             # identyczne tablice to różne wpisy. Trzy kontrastujące mechanizmy.
             evaluator=reject_specific_claim(must_have([
                 ["wartościow", "wartosciow", "strukturaln", "strukturalne", "po zawartości", "po zawartosci"],
                 ["GetHashCode", "Equals", "hash", "hashcode"],
                 ["płytk", "plytk", "tablic", "array", "referencyjna równość pól",
                  "referencyjna rownosc pol", "referencje pól", "referencje pol"],
             ]), ["wszystkich pól", "wszystkich pol", "zawsze po zawartości",
                   "zawsze po zawartosci", "pełna strukturalna", "pelna strukturalna"]),
             solution=(
                 "`record` ma WARTOŚCIOWĄ (strukturalną) równość — `Equals` i `GetHashCode` "
                 "liczą się z pól, a nie z tożsamości referencji. Ale dla pól SKALARNYCH to "
                 "porównanie po wartości, a dla pól REFERENCYJNYCH (np. TABLIC) równość jest "
                 "PŁYTKA: dwie identycznie wyglądające tablice to różne referencje, więc "
                 "obiekty o tych samych danych dostają różne HASH-e i trafiają do osobnych "
                 "wpisów słownika. Osobny mechanizm: MUTACJA KLUCZA po wstawieniu (zmiana "
                 "pola) też zmienia hash i wpis znika z indeksu — dlatego klucze robi się "
                 "NIEMUTOWALNE (`init`, `with`)."
             ),
             expect="""record ma równość strukturalną (pola); mutowalny klucz psuje hash w słowniku.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: płytk, plytk, tablic, array, referencyjna równość pól, referencyjna rownosc pol, referencje pól, referencje pol.""")
]


def fill() -> None:
    register(_T)
