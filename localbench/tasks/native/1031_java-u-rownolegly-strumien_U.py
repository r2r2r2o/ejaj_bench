# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=java-u-rownolegly-strumien
# verifier_kind=consistency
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
"""java-u-rownolegly-strumien — Java: równoległy strumień gubi wyniki i daje różne sumy

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="java-u-rownolegly-strumien", domain="java", level=6,
             title="Java: równoległy strumień gubi wyniki i daje różne sumy",
             prompt=(
                 "Po przełączeniu potoku na wariant równoległy wyniki zmieniają się między "
                 "uruchomieniami, a część elementów znika. Opisz, co złamano, i jak zaprojektować "
                 "przetwarzanie równoległe poprawnie, wraz z kryteriami opłacalności."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["współdzielon", "wspoldzielon", "mutable", "mutowaln", "wspólna kolekcja", "wspolna kolekcja"],
                 ["niezmiennik", "immutable", "zbieracz", "collector", "redukcj", "akumulator"],
                 ["efekt uboczn", "side effect", "stan", "zapis do", "nieatomow", "nie atomow", "wyścig"],
                 ["kolejnoś", "kolejnos", "kolejn", "encounter order", "uporządk", "uporzadk", "niedeterminiz"],
                 ["podział", "spliterator", "partycj", "próg", "prog", "opłacaln", "oplacaln", "narzut"],
             ]),
             solution=(
                 "Złamano zasady bezpieczeństwa działań równoległych: potok zapisywał do "
                 "WSPÓŁDZIELONEJ, MUTOWALNEJ kolekcji — to EFEKT UBOCZNY i WYŚCIG, więc elementy "
                 "giną albo trafiają dwa razy. Poprawnie: potok ma być BEZSTANOWY, a wynik "
                 "zbiera ZBIERACZ (collector) albo REDUKCJA, która zakłada nowy AKUMULATOR na "
                 "wątek i scala je na końcu. KOLEJNOŚĆ zależy od źródła i operacji: uporządkowany "
                 "List.parallelStream().map(...).toList() zachowuje encounter order, natomiast "
                 "forEach z efektami ubocznymi nie gwarantuje kolejności; forEachOrdered ją zachowuje. "
                 "Trzecia rzecz to "
                 "OPŁACALNOŚĆ: podział (Spliterator) i scalanie mają NARZUT, więc zysk jest "
                 "tylko przy dużych, kosztownych porcjach i danych, które dobrze się dzielą; "
                 "przy małych zadaniach albo źródle o złym PODZIALE wynik jest gorszy niż "
                 "sekwencyjnie."
             ),
             expect="Współdzielona mutowalna kolekcja i efekt uboczny; zbieracz bezstanowy, kolejność, opłacalność podziału.")
]


def fill() -> None:
    register(_T)
