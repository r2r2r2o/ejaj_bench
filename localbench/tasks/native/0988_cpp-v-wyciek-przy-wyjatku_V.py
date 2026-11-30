# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=cpp-v-wyciek-przy-wyjatku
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
"""cpp-v-wyciek-przy-wyjatku — C++: wyciek przy wyjątku w konstruktorze (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="cpp-v-wyciek-przy-wyjatku", domain="cpp", level=5,
             tags=["edge"],
             title="C++: wyciek przy wyjątku w konstruktorze (V)",
             prompt=(
                 "Klasa alokuje w konstruktorze trzy zasoby przez `new`, a przy alokacji drugiego "
                 "rzuca wyjątek. Destruktor nie zostanie wywołany. Wyjaśnij, dlaczego wycieka "
                 "pamięć i jak zbudować klasę tak, żeby wycieku nie było nawet przy wyjątku."
             ),
             max_tokens=900,
             evaluator=must_have([
                 # „wyjątek" i „destruktor" są w treści — punkt wymaga ZWIĄZKU
                 # przyczynowego (obiekt nieukończony → destruktor nie wołany)
                 ["nie zostanie wywołan", "nie jest wywoływan", "nie zostaje wywołan",
                  "nie nastąpi", "obiekt nie jest w pełni", "obiekt nie został utworzon"],
                 ["raii", "unique_ptr", "smart pointer", "inteligentn", "wektor", "std::vector"],
                 ["składow", "skladow", "członk", "czlonk", "destruktor składow", "kolejności odwrotn",
                  "kolejnosci odwrotn"],
                 ["zwalnia", "zwolni", "odzyska", "wraca", "automatyczn"],
             ]),
             solution=(
                 "Gdy KONSTRUKTOR rzuci WYJĄTEK, obiekt nie zostaje w pełni utworzony, więc jego "
                 "DESTRUKTOR NIE ZOSTANIE WYWOŁANY — a zasoby przydzielone wcześniej (pierwsze "
                 "`new`) nie mają jak zostać zwolnione. To WYCIEK pamięci, niezależny od tego, "
                 "że reszta kodu jest poprawna. Rozwiązanie: RAII — zamiast gołych wskaźników "
                 "trzymać zasoby w obiektach, których destruktor zwalnia pamięć: `std::unique_ptr` "
                 "albo `std::vector`. Wtedy przy WYJĄTKU uruchamiają się destruktory już "
                 "utworzonych składowych i pamięć wraca. Kolejność jest odwrotna do kolejności "
                 "tworzenia, więc zwalniane jest dokładnie to, co powstało."
             ),
             expect="""Destruktor nie jest wołany przy wyjątku w konstruktorze → wyciek; RAII (unique_ptr, vector) zwalnia zasoby przez destruktory składowych.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: nie zostanie wywołan, nie jest wywoływan, nie zostaje wywołan, nie nastąpi, obiekt nie jest w pełni, obiekt nie został utworzon.""")
]


def fill() -> None:
    register(_T)
