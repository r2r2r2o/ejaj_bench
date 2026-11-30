# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ps-h-blad-nie-zatrzymuje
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
"""ps-h-blad-nie-zatrzymuje — PowerShell: skrypt kończy się sukcesem mimo błędów w środku

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ps-h-blad-nie-zatrzymuje", domain="powershell", level=4,
             tags=["edge", "statyczna"],
             title="PowerShell: skrypt kończy się sukcesem mimo błędów w środku",
             prompt=(
                 "Skrypt wypisuje kilka czerwonych komunikatów, a mimo to proces kończy się "
                 "kodem sukcesu i potok wdrażania idzie dalej. Wyjaśnij, jakie rodzaje błędów "
                 "występują i jak wymusić przerwanie."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["nieprzerywaj", "nieprzerywajac", "non-terminating", "nie zatrzym", "kontynuuj", "ostrzeżen", "ostrzezen"],
                 ["przerywaj", "przerywajac", "terminating", "zatrzym", "przerwij", "wyjątek", "wyjatek"],
                 ["kod", "exit", "wyjścia", "wyjscia", "status", "sukces", "zero", "0"],
                 ["preferencj", "erroraction", "stop", "tryb", "globaln", "na cały skrypt", "na caly skrypt"],
             ]),
             solution=(
                 "Polecenia mają dwa rodzaje błędów: PRZERYWAJĄCE, które kończą dane polecenie i "
                 "lecą jako WYJĄTEK, oraz NIEPRZERYWAJĄCE, które tylko wypisują komunikat i "
                 "idą dalej. Domyślnie większość to te drugie, więc skrypt kończy się KODEM "
                 "SUKCESU (zero), a potok wdrażania uznaje, że wszystko się udało. Naprawa: "
                 "ustawić PREFERENCJĘ zachowania błędów na „zatrzymaj” (w całym skrypcie na "
                 "początku, najlepiej w trybie ścisłym), opakować krytyczne kroki w obsługę "
                 "WYJĄTKÓW i jawnie ustawiać KOD WYJŚCIA przy wyjściu. Dodatkowo warto "
                 "uruchamiać w trybie, który niekontynuuje po żadnym błędzie, żeby cicha awaria "
                 "była niemożliwa — w automatyzacji to różnica między „działa” a „wygląda, że "
                 "działa”."
             ),
             expect="Błędy nieprzerywające nie zmieniają kodu wyjścia; ustawić ErrorAction stop i jawny kod wyjścia.")
]


def fill() -> None:
    register(_T)
