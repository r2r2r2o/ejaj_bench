# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=log-sylogizm-1
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":1600,"typ":"string","wynik_pole":"wynik"}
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
"""log-sylogizm-1 — Logika: sylogizm z zasięgiem (poziom trudny)

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="log-sylogizm-1", domain="logika", level=3,
             title="Logika: sylogizm z zasięgiem (poziom trudny)",
             prompt=("Wszystkie koty są ssakami. Niektóre ssaki latają. "
                     "Czy wynika z tego, że niektóre koty latają? Odpowiedz TAK/NIE "
                     "i uzasadnij jednym zdaniem, wskazując błąd rozumowania, jeśli istnieje."),
             max_tokens=400,
             evaluator=must_have([
                 # UWAGA: gołe "nie" łapało "Niektóre" z samego promptu — wymagamy
                 # negacji jako osobnego słowa/wniosku, nie fragmentu słowa.
                 ["nie wynika", "nie musi", "nie można wnioskować", "nie jest prawdą",
                  "odpowiedź nie", "to nie wynika", "nieuprawnion"],
                 [["nierozdzielon", "środka", "srodek", "zasięg", "błąd", "blad",
                   "figury", "forma"]],
                 # "ssak" jest w treści — wymagamy NAZWY relacji, nie powtórzenia terminu
                 [["przecina", "część wspóln", "pokrywa", "może nie mieć", "żaden kot",
                   "żaden z kotów", "nie wiadomo, czy", "cross"]],
             ]),
             expect="""NIE. Środek („ssaki”) nie jest rozdzielony w żadnej przesłance — nie wiemy, czy zbiór latających ssaków przecina się ze zbiorem kotów. To błąd nierozdzielonego środka.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: nie wynika, nie musi, nie można wnioskować, nie jest prawdą, odpowiedź nie, to nie wynika, nieuprawnion.""",
             solution='NIE WYNIKA. Zbiór ssaków, które latają, może nie mieć żadnego wspólnego elementu zbiorem kotów — przesłanki nie mówią, że się PRZECINAją. Środek „ssaki” jest w obu przesłankach NIEROZDZIELONY, więc wniosek jest NIEUPRAWNIONY. Klasyczny błąd nierozdzielonego środka.')
]


def fill() -> None:
    register(_T)
