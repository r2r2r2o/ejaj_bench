# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=msbuild-v-beforetargets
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
"""msbuild-v-beforetargets — MSBuild: cel uruchamiany w złej kolejności (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='msbuild-v-beforetargets', domain='msbuild',
             level=5,
             tags=[],
             title='MSBuild: cel uruchamiany w złej kolejności (V)',
             prompt='Cel ma się wykonać przed kompilacją, ale plik, który generuje, pojawia się po niej i kompilator go nie widzi. Z czego wynika kolejność i jak ją ustalić?',
             max_tokens=950,
             evaluator=must_have([
                 ['beforetargets', 'before targets', 'aftertargets', 'targets='],
                 ['zależnoś', 'zaleznos', 'graf', 'depends'],
                 ['kolejnoś', 'kolejnosc', 'przed', 'kolejności wykonania', 'kolejnosci wykonania'],
                 ['import', 'sdk', 'pliku projektu', 'kolejność importu', 'kolejnosc importu'],
             ]),
             solution='Kolejność w MSBuild wynika z dwu rzeczy naraz: atrybutów zależności (DependsOnTargets, BeforeTargets, AfterTargets) oraz KOLEJNOŚCI IMPORTÓW plików. Jeśli cel definiuje BeforeTargets w pliku zaimportowanym PÓŹNIEJ niż definicja celu docelowego, MSBuild i tak go podłączy, ale gdy dwa pliki nadpisują ten sam cel, wygrywa ostatni import — stąd efekt „po kompilacji”. Diagnostyka: uruchomić budowanie z logiem szczegółowym i sprawdzić rzeczywistą kolejność wykonania, a nie kolejność w pliku. Naprawa: jawnie wpisać zależność przez DependsOnTargets, przenieść generowanie do celu, od którego KOMPILACJA już zależy (np. do BeforeTargets="CoreCompile"), i pilnować, że plik definiujący cel jest importowany PO plikach SDK, które ten cel nadpisują.',
             expect='Kolejność w MSBuild wynika z dwu rzeczy naraz: atrybutów zależności (DependsOnTargets, BeforeTargets, AfterTargets) oraz KOLEJNOŚCI IMPORTÓW plików.')
]


def fill() -> None:
    register(_T)
