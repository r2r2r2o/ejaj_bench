# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=kod-u-atomowy-zapis-wielu-plikow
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
"""kod-u-atomowy-zapis-wielu-plikow — Kod: atomowa zmiana wielu plików (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="kod-u-atomowy-zapis-wielu-plikow", domain="kod", level=6,
             title="Kod: atomowa zmiana wielu plików (U)",
             prompt=(
                 "Funkcja `zapisz_wszystko(pliki: dict[str, str])` ma zapisać kilka plików "
                 "tak, żeby po awarii w połowie albo były zapisane WSZYSTKIE, albo ŻADEN. "
                 "Napisana naiwnie pętla `for nazwa, treść in pliki.items(): open(nazwa, 'w')` "
                 "zostawia pliki w niepełnym stanie, gdy zabraknie miejsca na dysku. "
                 "Wyjaśnij, dlaczego sama obsługa wyjątku i kasowanie plików po błędzie "
                 "wciąż nie jest poprawna, i opisz wykonanie, które jest odporne na awarię "
                 "w dowolnym momencie. Wspomnij o roli katalogu na pliki tymczasowe."
             ),
             max_tokens=1100,
             evaluator=must_have([
                 ["atomow", "wszystko albo nic", "niepodzieln"],
                 ["fsync", "flush", "potwierdzen"],
                 ["rename", "przemianowan", "zamian"],
                 ["katalog tymczasow", "katalogu tymczasow", "staging", "osobny katalog"],
                 ["rollback", "wycof", "odzyskiwan", "recovery", "sprząt", "sprzat"],
                 ["manifest", "wskaźnik", "wskaznik", "generacj", "wersj katalog"],
             ]),
             solution=("Wyjątek i sprzątanie nie chronią przed utratą zasilania; kasowanie może "
                       "się przerwać i zniszczyć stare dane. Sekwencja rename poszczególnych "
                       "plików nie jest atomowa jako całość: awaria między nimi daje mieszankę. "
                       "Przy współpracujących czytelnikach przygotuj nową generację w katalogu "
                       "tymczasowym na tym samym systemie plików, zapisz dane, fsync plików "
                       "i katalogów zgodnie z gwarancjami platformy. Następnie atomowo zamień "
                       "jeden manifest lub wskaźnik aktywnej generacji i fsync katalogu po rename. "
                       "Czytelnicy muszą odczytywać tę samą generację według wskaźnika; starej "
                       "nie usuwa się przed końcem ich odczytów. Recovery po restarcie sprawdza "
                       "manifest i sprząta nieopublikowane generacje; rollback nie może zależeć "
                       "wyłącznie od finally. Bez takiego protokołu ani transakcyjnego systemu "
                       "plików nie ma ogólnej atomowości wielu niezależnych nazw."),
             expect="""Przygotuj i utrwal generację; atomowo opublikuj jeden manifest/wskaźnik przy współpracujących czytelnikach, zapewnij recovery i sprzątanie.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: fsync, flush, potwierdzen, rename, przemianowan, zamian, katalog tymczasow, katalogu tymczasow, staging, osobny katalog.""")
]


def fill() -> None:
    register(_T)
