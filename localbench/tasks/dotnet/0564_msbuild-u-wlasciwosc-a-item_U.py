# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=msbuild-u-wlasciwosc-a-item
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""msbuild-u-wlasciwosc-a-item — MSBuild: właściwość i element o tej samej nazwie (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='msbuild-u-wlasciwosc-a-item', domain='msbuild',
             level=6,
             tags=[],
             title='MSBuild: właściwość i element o tej samej nazwie (U)',
             prompt='Cel odwołuje się do nazwy, która raz zwraca wartość, a raz listę plików. Budowanie działa albo nie, w zależności od pliku wejściowego. Wyjaśnij różnicę i sposób diagnozy.',
             max_tokens=1100,
             evaluator=must_have([
                 ['właściwoś', 'wlasciwos', 'property'],
                 ['item', 'element'],
                 ['$(', '@('],
                 ['rozróżnij', 'rozroznij', 'inna składnia', 'składnia', 'skladnia'],
             ]),
             solution='MSBuild ma dwa odrębne rodzaje danych: WŁAŚCIWOŚĆ (property), do której odwołujemy się przez $() i która ma jedną wartość, oraz ELEMENT (item), do którego odwołujemy się przez @() i który jest LISTĄ. Ta sama nazwa w obu przestrzeniach nie koliduje, ale wywołanie z niewłaściwą SKŁADNIĄ daje puste albo dziwne wyniki: `@(X)` bez zdefiniowanych elementów jest puste, a `$(X)` zamiast elementu zwraca pusty napis. Stąd objaw „raz działa, raz nie” — zależy, czy pliki pasujące do wzorca istnieją. Diagnoza: wypisać oba warianty w celu diagnostycznym (`<Message Text="prop=$(X) items=@(X)" />`), sprawdzić definicję i kolejność (elementy są znane po wykonaniu Include). Zasada: nie używać tej samej nazwy dla właściwości i elementu, bo to prosta droga do pomyłki przy składni.', expect="""MSBuild ma dwa odrębne rodzaje danych: WŁAŚCIWOŚĆ (property), do której odwołujemy się przez $() i która ma jedną wartość, oraz ELEMENT (item), do którego odwołujemy się przez @() i który jest LISTĄ. Ta sama nazwa w obu przestrzeniach nie koliduje, ale wywołanie z niewłaściwą SKŁADNIĄ daje puste albo dziwne wyniki: `@(X)` bez zdefiniowanych elementów jest puste, a `$(X)` zamiast elementu zwraca pusty napis. Stąd objaw „raz działa, raz nie” — zależy, czy pliki pasujące do wzorca istnieją. Diagnoza: wypisać oba warianty w celu diagnostycznym (`<Message Text="prop=$(X) items=@(X)" />`), sprawdzić definicję i kolejność (elementy są znane po wykonaniu Include). Zasada: nie używać tej samej nazwy dla właściwości i elementu, bo to prosta droga do pomyłki przy składni.""")
]


def fill() -> None:
    register(_T)
