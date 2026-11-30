# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=py-v-kopiowanie-obiektu
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_python_dane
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
"""py-v-kopiowanie-obiektu — Python: kopia, która dzieli stan z oryginałem (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have
import copy

_T: list[Task] = [
    Task(key="py-v-kopiowanie-obiektu", domain="python",
             level=5,
             title="Python: kopia, która dzieli stan z oryginałem (V)",
             prompt=(
                 "`nowy = copy.copy(stary)` zamknął sprawę płytkiej kopii, ale po zmianie "
                 "zagnieżdżonej listy w `nowy` zmieniła się też w `stary`. Student twierdzi, że "
                 "„copy.copy robi kopię, więc obiekty są niezależne”. Wyjaśnij różnicę i podaj, "
                 "kiedy trzeba użyć innego narzędzia."
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["deepcopy", "deep copy", "głębok", "glebok"],
                 ["płytk", "plytk", "shallow"],
                 ["zagnieżdż", "zagniezdz", "wewnętrzn", "wewnetrzn"],
                 ["ten sam obiekt", "współdziel", "wspoldziel", "te same referencje",
                  "te same obiekty", "nie kopiuje"],
                 ["niemutowaln", "niezmienn", "immutable", "mutowaln"],
                 # F0419: deepcopy standardowych kontenerów NIE zapętla się na
                 # cyklach — memo zachowuje cykl i współdzielenie (kontrola: kopia
                 # listy wskazującej na siebie jest niezależna i cykliczna).
                 ["memo", "cykl", "zapętl", "zapetl"],
             ]),
             solution=(
                 "PŁYTKA kopia (shallow) tworzy nowy obiekt najwyższego poziomu, ale ELEMENTY "
                 "wskazują na TE SAME OBIEKTY — przy liście zagnieżdżonej nowa lista ma nową "
                 "tablicę referencji, ale do tych samych WEWNĘTRZNYCH list. Zmiana "
                 "zagnieżdżonego obiektu jest więc widoczna w obu miejscach, bo to wciąż jeden "
                 "obiekt. DEEPCOPY rekurencyjnie kopiuje CAŁE drzewo: nowe listy wewnątrz, nowe "
                 "słowniki, nowe obiekty — i dopiero wtedy struktury są niezależne. "
                 "Kiedy które: shallow wystarcza, gdy elementy są NIEMUTOWALNE (liczby, napisy, "
                 "krotki bez mutowalnych środków) albo gdy świadomie chcesz współdzielić dane; "
                 "deepcopy jest konieczna przy zagnieżdżonych strukturach MUTOWALNYCH. Uwagi "
                 "praktyczne: deepcopy jest kosztowna, ale na CYKLACH się nie zapętla — MEMO "
                 "(słownik już skopiowanych obiektów) sprawia, że kopia listy wskazującej na "
                 "siebie zachowuje cykl i współdzielenie. Plików ani połączeń sieciowych nie "
                 "da się sensownie skopiować — deepcopy kończy się tam błędem TypeError, bo "
                 "uchwytu nie da się powielić. Często najlepszym rozwiązaniem nie jest żadna "
                 "kopia, tylko "
                 "struktura niemutowalna (krotki, dataclasses(frozen=True)), bo wtedy problem "
                 "przestaje istnieć."
             ),
             expect="""Płytka kopia dzieli zagnieżdżone obiekty; deepcopy kopiuje całe drzewo. Najlepiej używać struktur niemutowalnych.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: ten sam obiekt, współdziel, wspoldziel, te same referencje, te same obiekty, nie kopiuje, memo, cykl, zapętl, zapetl.""")
]


def fill() -> None:
    register(_T)
