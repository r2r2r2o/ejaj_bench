# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wcf-v-wydajnosc-sesja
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
"""wcf-v-wydajnosc-sesja — WCF: tysiąc wywołań w pętli trwa minutę

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wcf-v-wydajnosc-sesja", domain="wcf", level=5,
             tags=["statyczna"],
             title="WCF: tysiąc wywołań w pętli trwa minutę",
             prompt=(
                 "Klient wywołuje usługę w pętli tysiąc razy; całość trwa bardzo długo, choć "
                 "pojedyncze wywołanie jest szybkie. Wyjaśnij, gdzie znika czas, i podaj sposoby "
                 "skrócenia."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["narzut", "koszt", "połączen", "połączenia", "polaczenia", "nawiązan", "nawiazan", "uwierzytelnien"],
                 ["jedn", "wielokrotn", "ponown", "współdziel", "wspoldziel", "reuse", "buforowan", "single"],
                 ["wsad", "grup", "batch", "paczk", "porcj", "jedno wywołanie", "zbiorcz"],
                 ["asynchroniczn", "równolegl", "rownolegl", "współbieżn", "wspolbiezn", "równolegle", "rownolegle"],
             ]),
             solution=(
                 "Czas znika na NARZUT połączenia: nawiązanie sesji, UWIERZYTELNIENIE, tworzenie "
                 "kanału i serializacja nagłówków powtarzają się przy każdym wywołaniu, mimo że "
                 "samo przetwarzanie jest krótkie. Sposoby: (1) WSPÓŁDZIELIĆ klienta/kanał i "
                 "tworzyć go JEDEN raz, buforować, zamiast konstruować w pętli; (2) łączyć "
                 "operacje w JEDNO WYWOŁANIE zbiorcze — grupować porcje (WSAD/BATCH) zamiast "
                 "tysiąca osobnych; (3) wywoływać RÓWNOLEGLE/asynchronicznie, jeśli operacje są "
                 "niezależne, pamiętając o limitach; (4) ograniczyć rozmiar nagłówków i "
                 "sprawdzić, czy nie włączono zbędnych zachowań (śledzenie, niezawodne "
                 "komunikaty) dla każdego wywołania. Uwaga: współdzielenie kanału ma reguły — po "
                 "błędzie kanału trzeba go odtworzyć, a klient nie zawsze jest bezpieczny dla "
                 "wielu wątków; dlatego mierzy się i wybiera świadomie."
             ),
             expect="Narzut połączenia i uwierzytelnienia; współdzielony kanał, wywołania zbiorcze i równoległe.")
]


def fill() -> None:
    register(_T)
