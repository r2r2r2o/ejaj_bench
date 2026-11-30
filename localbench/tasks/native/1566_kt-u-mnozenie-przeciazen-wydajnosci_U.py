# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=kt-u-mnozenie-przeciazen-wydajnosci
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
"""kt-u-mnozenie-przeciazen-wydajnosci — Kotlin: lambda w pętli tworzy milion obiektów

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="kt-u-mnozenie-przeciazen-wydajnosci", domain="kotlin", level=6,
             title="Kotlin: lambda w pętli tworzy milion obiektów",
             prompt=(
                 "Po zamianie pętli na łańcuch operacji na kolekcji profil pokazuje masę "
                 "alokacji i spadek wydajności na gorącej ścieżce. Opisz, skąd biorą się te "
                 "obiekty, i jak pisać kod równie czytelny, ale bez narzutu."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["obiekt", "alokacj", "instancj", "opakowan", "pochodn", "klasa anonimow"],
                 ["inline", "wstawien", "wstawian", "bez alokacji", "unikaj lambd", "wbudowan"],
                 ["sekwencj", "sequence", "leniw", "laz", "strumien", "potok"],
                 ["pudełk", "pudelk", "boxing", "typ prosty", "prymityw", "opakowanie liczb"],
             ]),
             solution=(
                 "Każda LAMBDA przekazana do funkcji wyższego rzędu jest zwykle OBIEKTEM "
                 "(klasą anonimową albo uchwytem), więc łańcuch operacji tworzy ich wiele na "
                 "jedno przejście — stąd masa ALOKACJI i praca odśmiecacza. Środki: (1) "
                 "funkcje przetwarzające kolekcje są oznaczane jako WSTAWIANE (inline), co "
                 "usuwa obiekt lambdy — dlatego łańcuch na kolekcji jest tańszy niż na "
                 "strumieniu obiektowym; (2) tam, gdzie potrzebna LENIWOŚĆ, użyć SEKWENCJI, "
                 "która nie tworzy kolekcji pośrednich, ale ma własny narzut — mierzyć; (3) "
                 "przy liczbach uważać na OPAKOWANIE (pudełkowanie) typów prostych i używać "
                 "wariantów wyspecjalizowanych lub tablic; (4) na najgorętszej ścieżce po "
                 "prostu napisać pętlę, jeśli pomiar pokaże, że warto."
             ),
             expect="Lambdy to obiekty; inline usuwa alokację, sekwencje dają leniwość, unikać boxingu.")
]


def fill() -> None:
    register(_T)
