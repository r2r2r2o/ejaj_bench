# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ps-v-transkrypcja-i-audyt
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
"""ps-v-transkrypcja-i-audyt — PowerShell: odtworzenie przebiegu skryptu po fakcie

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ps-v-transkrypcja-i-audyt", domain="powershell", level=5,
             tags=["statyczna"],
             title="PowerShell: odtworzenie przebiegu skryptu po fakcie",
             prompt=(
                 "Po incydencie zespół nie potrafi odtworzyć, co dokładnie zrobił skrypt na "
                 "serwerze. Opisz, co trzeba rejestrować i jak gromadzić zapisy, żeby nie "
                 "zapełniły dysku i były wiarygodne."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["transkrypcj", "transcript", "zapis sesji", "dziennik", "log"],
                 ["kto", "kiedy", "parametr", "wejści", "wejsc", "kontekst", "wywołując"],
                 ["wyjści", "wyjsc", "strumien", "błąd", "blad", "wynik", "kod wyjścia", "kod wyjscia"],
                 ["wersjonowan", "centraln", "zbiorcz", "agregacj", "wysyłk", "wysylk", "rotacj", "przechowywan"],
             ]),
             solution=(
                 "Rejestrować trzeba: TRANSKRYPCJĘ sesji albo DZIENNIK zdarzeń (nie tylko "
                 "komunikaty wypisywane ręcznie), KTO uruchomił, KIEDY, z jakimi PARAMETRAMI i "
                 "WEJŚCIEM oraz w jakim KONTEKŚCIE (maszyna, konto, wersja skryptu), a także "
                 "WYJŚCIE, STRUMIEŃ błędów i końcowy KOD WYJŚCIA. Gromadzenie: zapisy "
                 "WYSYŁAĆ do CENTRALNEGO, ZBIORCZEGO miejsca (AGREGACJA), z WERSJONOWANIEM "
                 "skryptów w tym samym systemie, żeby zapis wskazywał konkretną wersję, oraz z "
                 "ROTACJĄ i limitem PRZECHOWYWANIA, bo lokalne pliki bez rotacji zapełnią dysk i "
                 "stracą wartość. Wiarygodność: zapisy poza kontrolą operatora, znacznik czasu z "
                 "jednego źródła, a najlepiej pisanie do systemu, którego zwykły skrypt nie może "
                 "edytować."
             ),
             expect="Transkrypcja, kto/kiedy/parametry/kod wyjścia; centralna agregacja, rotacja i wersjonowanie.")
]


def fill() -> None:
    register(_T)
