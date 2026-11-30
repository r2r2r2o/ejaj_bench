# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ps-u-automatyzacja-bezpieczna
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
"""ps-u-automatyzacja-bezpieczna — PowerShell: skrypty operacyjne bez kontroli wersji i uprawnień

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ps-u-automatyzacja-bezpieczna", domain="powershell", level=6,
             tags=["statyczna"],
             title="PowerShell: skrypty operacyjne bez kontroli wersji i uprawnień",
             prompt=(
                 "Zespół operacyjny ma sto skryptów uruchamianych ręcznie, częściowo z konta "
                 "administratora. Opisz plan uporządkowania i wskaż najgroźniejsze ryzyka."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["repozytori", "kontrol", "wersjonowan", "git", "histori", "przegląd", "przeglad"],
                 ["podpis", "sygnatur", "podpisywan", "integralnośc", "integralnos", "zaufan", "certyfikat"],
                 ["najmniejsz", "least", "uprawnie", "konto", "rol", "tylko potrzebn", "tylko potrzebne"],
                 ["parametr", "jawn", "wejści", "wejsci", "walidacj", "sprawdzen", "nie na sztywno"],
                 ["log", "dziennik", "ślad", "slad", "audyt", "co uruchomiono", "wynik", "historia uruchomie"],
             ]),
             solution=(
                 "Porządkowanie po kolei: (1) do REPOZYTORIUM z KONTROLĄ WERSJI i HISTORIĄ, z "
                 "PRZEGLĄDEM zmian — bez tego nikt nie wie, co działa na produkcji; (2) "
                 "PODPISYWANIE skryptów i ograniczenie uruchamiania do ZAUFANYCH (integralność, "
                 "żeby podmieniony plik nie wykonał się po cichu); (3) odbieranie uprawnień: "
                 "uruchamianie z konta z NAJMNIEJSZYMI potrzebnymi prawami, a nie z "
                 "administratora „bo tak działa”; (4) PARAMETRY zamiast wartości NA SZTYWNO, z "
                 "WALIDACJĄ WEJŚCIA; (5) DZIENNIK i ŚLAD AUDYTOWY każdego uruchomienia — kto, "
                 "kiedy, z jakim wynikiem. Najgroźniejsze ryzyka: skrypt z pełnymi prawami "
                 "edytowany na produkcji, wstrzyknięcie treści przez parametr wklejony do "
                 "polecenia, brak możliwości odtworzenia, co dokładnie zmieniono, oraz klucze i "
                 "hasła wpisane w treści. Docelowo: skrypty jako potok z kontrolą, a nie ręczne "
                 "uruchamianie przez ludzi pod presją."
             ),
             expect="Repozytorium i przegląd, podpisy i integralność, najmniejsze uprawnienia, parametry z walidacją, ślad audytowy.")
]


def fill() -> None:
    register(_T)
