# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wzorce-v-fabryka-a-di
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=logika_rozumowanie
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
"""wzorce-v-fabryka-a-di — Wzorce: fabryka a wstrzykiwanie zależności (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='wzorce-v-fabryka-a-di', domain='wzorce',
             level=5,
             tags=[],
             title='Wzorce: fabryka a wstrzykiwanie zależności (V)',
             prompt='Kod tworzy obiekty przez fabrykę z instrukcją warunkową, a jednocześnie korzysta z kontenera zależności. Role się mieszają. Kiedy co stosować?',
             max_tokens=950,
             evaluator=must_have([
                 ['tworzenie obiektów', 'tworzenie obiektow', 'odpowiada za tworzenie'],
                 ['wstrzykiwanie zależności', 'wstrzykiwanie zaleznosci', 'dostarczenie'],
                 ['konstruktory', 'tworzenia obiektów', 'polityka wyboru'],
                 ['wstrzyknięta', 'wstrzyknieta', 'rejestracja w kontenerze'],
             ]),
             solution='FABRYKA odpowiada za TWORZENIE obiektów, gdy wybór typu jest częścią logiki (na podstawie danych, konfiguracji, czasu). WSTRZYKIWANIE ZALEŻNOŚCI odpowiada za DOSTARCZENIE gotowych zależności do obiektu i przenosi decyzję o implementacji poza niego. Mieszanie ról kończy się tym, że fabryka sięga do kontenera, a kontener zna szczegóły tworzenia — powstaje ukryta ZALEŻNOŚĆ i kod przestaje być testowalny. Zasada: kontener buduje graf na starcie, a fabryka jest zwykłą zależnością wstrzykniętą tam, gdzie wybór naprawdę zależy od DANYCH. Jeśli fabryka tylko woła konstruktory bez warunków, jest zbędna — wystarczy rejestracja w kontenerze. Jeśli kontener musi znać POLITYKĘ wyboru, to sygnał, że wybór należy do fabryki.',
             expect="""FABRYKA odpowiada za TWORZENIE obiektów, gdy wybór typu jest częścią logiki (na podstawie danych, konfiguracji, czasu).

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: wstrzykiwanie zależności, wstrzykiwanie zaleznosci, dostarczenie, konstruktory, tworzenia obiektów, polityka wyboru, wstrzyknięta, wstrzyknieta, rejestracja w kontenerze.""")
]


def fill() -> None:
    register(_T)
