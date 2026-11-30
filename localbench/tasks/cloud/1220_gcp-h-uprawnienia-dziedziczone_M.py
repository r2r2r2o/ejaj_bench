# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=gcp-h-uprawnienia-dziedziczone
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
"""gcp-h-uprawnienia-dziedziczone — GCP: użytkownik ma dostęp do projektu, choć nie nadano mu roli

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="gcp-h-uprawnienia-dziedziczone", domain="gcp", level=3,
             tags=["statyczna"],
             title="GCP: użytkownik ma dostęp do projektu, choć nie nadano mu roli",
             prompt=(
                 "Konto nie ma żadnej roli w projekcie, a mimo to widzi i zmienia zasoby. "
                 "Wyjaśnij, skąd bierze się uprawnienie i jak to sprawdzić."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["dziedzicz", "odziedzicz", "wyżej", "wyzej", "folder", "organizacj"],
                 ["grupa", "group", "zespół", "zespol", "członkostw", "czlonkostw"],
                 ["wiązan", "wiazan", "policy", "binding", "przydział", "przydzial", "rol"],
                 ["skuteczn", "effective", "efektywn", "policy analyzer", "podgląd", "podglad", "narzędzi"],
             ]),
             solution=(
                 "Uprawnienia DZIEDZICZĄ się w dół hierarchii: rola nadana w ORGANIZACJI lub "
                 "FOLDERZE obowiązuje też w projekcie, choć w projekcie nie ma żadnego WIĄZANIA. "
                 "Drugi, częstszy powód: rola nadana GRUPIE, do której konto należy — patrzy się "
                 "na konto, a trzeba patrzeć na CZŁONKOSTWO. Dlatego sprawdza się SKUTECZNE "
                 "UPRAWNIENIA, nie samą politykę projektu: narzędzie pokazuje, z którego "
                 "poziomu i przez którą grupę przyszła dana rola."
             ),
             expect="""Dziedziczenie z folderu/organizacji oraz role przez grupy; sprawdzić skuteczne uprawnienia.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: grupa, group, zespół, zespol, członkostw, czlonkostw.""")
]


def fill() -> None:
    register(_T)
