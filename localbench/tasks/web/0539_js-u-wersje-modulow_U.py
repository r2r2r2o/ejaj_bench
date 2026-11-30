# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=js-u-wersje-modulow
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=web_api_formaty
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
"""js-u-wersje-modulow — JavaScript: dwie wersje tej samej biblioteki w jednym pakiecie

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="js-u-wersje-modulow", domain="javascript", level=6,
             title="JavaScript: dwie wersje tej samej biblioteki w jednym pakiecie",
             prompt=(
                 "Po aktualizacji jednej zależności aplikacja działa, ale wielkość pakietu "
                 "rosła dwukrotnie, a porównanie instancji klasy z biblioteki zwraca fałsz. "
                 "Opisz mechanizm i strategię naprawy w projekcie z wieloma pakietami."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["duplikat", "dwie wersje", "dwie kopie", "zduplikowan", "wielokrotn", "kilka wersji"],
                 ["drzewo zależnoś", "drzewo zaleznos", "graf", "hoist", "podnoszen", "podnoszenie", "zagnieżdżon", "zagniezdzon"],
                 ["zakres", "semver", "zgodn", "kompatybiln", "wersj", "przedział", "przedzial"],
                 ["jeden egzemplarz", "jedna instancja", "dedup", "wymuś wersj", "wymus wersj", "rezolucj", "resolution"],
                 ["pakiet", "monorepo", "wspóln", "wspoln", "bibliotek", "zewnętrzn", "zewnetrzn", "peer"],
             ]),
             solution=(
                 "Menedżer pakietów buduje DRZEWO ZALEŻNOŚCI i może ZAGNIEŻDŻAĆ różne wersje "
                 "tego samego pakietu, jeśli PRZEDZIAŁY wersji się nie przecinają — powstaje "
                 "DUPLIKAT: dwa egzemplarze kodu, dwa razy większy PAKIET i dwie różne "
                 "TOŻSAMOŚCI klas, więc porównanie instancji i sprawdzanie typu zawodzą "
                 "(instanceof fałsz). Naprawa: (1) ujednolicić PRZEDZIAŁY wersji i wymusić JEDNĄ "
                 "wersję mechanizmem rezolucji/nadpisania w menedżerze; (2) w monorepo trzymać "
                 "WSPÓLNĄ bibliotekę w jednym miejscu i deklarować ją jako zależność "
                 "zewnętrzną (peer), żeby konsumenci nie wnosili własnych kopii; (3) sprawdzać w "
                 "CI rozmiar pakietu i listę duplikatów, bo problem lubi wracać przy każdej "
                 "aktualizacji. Uwaga: podnoszenie (hoisting) maskuje problem lokalnie i "
                 "ujawnia go dopiero po publikacji."
             ),
             expect="""Zagnieżdżone duplikaty w drzewie; wymusić jedną wersję, wspólna biblioteka w monorepo, kontrola w CI.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: jeden egzemplarz, jedna instancja, dedup, wymuś wersj, wymus wersj, rezolucj, resolution.""")
]


def fill() -> None:
    register(_T)
