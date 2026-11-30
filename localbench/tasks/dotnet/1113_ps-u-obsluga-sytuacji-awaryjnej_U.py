# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ps-u-obsluga-sytuacji-awaryjnej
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
"""ps-u-obsluga-sytuacji-awaryjnej — PowerShell: co ma zrobić skrypt, gdy serwer nie odpowiada

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ps-u-obsluga-sytuacji-awaryjnej", domain="powershell", level=6,
             tags=["statyczna"],
             title="PowerShell: co ma zrobić skrypt, gdy serwer nie odpowiada",
             prompt=(
                 "Skrypt wdrażający zatrzymuje się na pierwszym problemie z siecią i zostawia "
                 "środowisko w połowie zmienionym. Opisz, jak zaprojektować reakcję na awarie "
                 "kolejnych kroków i jak przywrócić spójny stan."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["ponów", "ponow", "ponawian", "retry", "prób", "prob", "odczek", "opóźnien", "opoznien"],
                 ["sprawdz", "weryfikacj", "kontrol", "potwierdz", "potwierdzen", "czy się udało", "czy sie udalo"],
                 ["przywróc", "przywroc", "cofn", "rollback", "wycofan", "kompensacj", "poprzedni stan"],
                 ["log", "raport", "kod wyjścia", "kod wyjscia", "komunikat", "zapis"],
                 ["zależnośc", "zaleznosc", "kolejnośc", "kolejnosc", "etap", "krok po kroku", "idempotentn"],
             ]),
             solution=(
                 "Reakcja na awarie: (1) PONAWIANIE z ODCZEKANIEM i rosnącym OPÓŹNIENIEM tylko "
                 "dla błędów przejściowych, z ograniczoną LICZBĄ PRÓB; (2) WERYFIKACJA po każdym "
                 "kroku — SPRAWDZENIE, czy efekt faktycznie wystąpił (POTWIERDZENIE stanu), a nie "
                 "tylko brak błędu; (3) KOMPENSACJA: każdy krok ma zdefiniowane PRZYWRÓCENIE "
                 "poprzedniego stanu (WYCOFANIE zmian), wykonywane w kolejności odwrotnej; (4) "
                 "LOG i RAPORT z jawnym KODEM WYJŚCIA i KOMUNIKATEM, który mówi, na którym KROKU "
                 "przerwano i co zostało zmienione. Projektowo: kroki powinny być IDEMPOTENTNE i "
                 "wykonywane w jawnej KOLEJNOŚCI ZALEŻNOŚCI, żeby wznowienie po awarii nie "
                 "dublowało efektów. Wniosek: skrypt nie może „paść w połowie” bez śladu — musi "
                 "albo doprowadzić do końca, albo wrócić do spójnego stanu i powiedzieć, gdzie "
                 "jest."
             ),
             expect="Ponawianie z opóźnieniem, weryfikacja efektu, kompensacja w odwrotnej kolejności, log i kod wyjścia, kroki idempotentne.")
]


def fill() -> None:
    register(_T)
