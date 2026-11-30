# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=androidsdk-h-uprawnienie-a-poziom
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
"""androidsdk-h-uprawnienie-a-poziom — Android SDK: uprawnienie a poziom API (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='androidsdk-h-uprawnienie-a-poziom', domain='androidsdk', level=4, tags=["edge", "statyczna"],
             title='Android SDK: uprawnienie a poziom API (H)',
             prompt='Aplikacja działa na Androidzie 12, a na 13 nie widzi plików, choć ma uprawnienie do pamięci. Jaki mechanizm się zmienił?',
             max_tokens=900,
             evaluator=must_have([
                 ['api 33', 'poziomie api', 'poziom api', 'roz dzielone', 'rozdzielone'],
                 ['granularn', 'drobnoziarnist', 'medi'],
                 ['read_media_images', 'read_external_storage', 'granularne'],
                 ['sprawdz', 'sprawdź', 'runtime', 'w czasie dzialania', 'w czasie działania'],
             ]),
             solution='To możliwa, lecz nie jedyna przyczyna: dla aplikacji z targetSdk co najmniej API 33 na Androidzie 13 dostęp do mediów innych aplikacji wymaga granularnych READ_MEDIA_IMAGES, READ_MEDIA_VIDEO lub READ_MEDIA_AUDIO zamiast READ_EXTERNAL_STORAGE. Sprawdź targetSdk, rodzaj i właściciela pliku oraz zgodę runtime; sam system Android 13 nie dowodzi tej diagnozy. Dla dokumentów rozważ SAF, dla wybranych zdjęć Photo Picker, a dla starszych targetów sprawdź reguły zgodności.',
             expect="""Dla targetSdk API 33+ i mediów innych aplikacji użyj granularnych READ_MEDIA_* i zgody runtime. Sprawdź typ pliku; SAF/Photo Picker to alternatywy.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: read_media_images, read_external_storage, granularne.""")
]


def fill() -> None:
    register(_T)
