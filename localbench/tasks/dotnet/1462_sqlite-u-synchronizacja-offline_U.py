# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=sqlite-u-synchronizacja-offline
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=bazy_orm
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
"""sqlite-u-synchronizacja-offline — SQLite: te same dane zmieniane offline na dwóch urządzeniach

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="sqlite-u-synchronizacja-offline", domain="sqlite", level=6,
             title="SQLite: te same dane zmieniane offline na dwóch urządzeniach",
             prompt=(
                 "Aplikacja działa także bez sieci: użytkownik zmienia dane na telefonie i na "
                 "laptopie. Opisz, jak pogodzić te zmiany po połączeniu, i jakich sytuacji nie da "
                 "się pogodzić bez pytania użytkownika."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["konflikt", "kolizj", "rozbieżn", "rozbiezn", "dwóch wersji", "dwoch wersji", "sprzeczn"],
                 ["znacznik", "wersj", "numer", "kolejn", "sekwencj"],
                 ["scal", "scalen", "rozstrzyg", "ostatni zapis", "autor", "reguł", "regul", "priorytet"],
                 ["kolejk", "kolejka", "zsynchronizowan", "ponów", "ponow", "zaległośc", "zaleglos"],
                 ["identyfikator", "uuid", "guid", "nadawan", "klient", "lokaln", "lokalnie"],
             ]),
             solution=(
                 "Podstawa: każdy wiersz dostaje globalny IDENTYFIKATOR nadawany po stronie "
                 "KLIENTA (UUID/GUID), żeby rekordy z różnych urządzeń nie kolidowały, oraz "
                 "ZNACZNIK WERSJI i numer SEKWENCJI zmian. Zmiany lokalne trafiają do KOLEJKI "
                 "operacji i są wysyłane po odzyskaniu sieci; przy ROZBIEŻNOŚCI wykrywany jest "
                 "KONFLIKT (ta sama wersja zmieniona w dwóch miejscach). Rozstrzyganie: reguły "
                 "automatyczne — SCALANIE pól niezależnych, „ostatni zapis wygrywa” z AUTOREM i "
                 "PRIORYTETEM urządzenia — albo interwencja użytkownika. Nie da się pogodzić bez "
                 "pytania: zmian tego samego pola na dwie różne wartości (semantyka nie mówi, "
                 "która jest właściwa), usunięcia u jednego i edycji u drugiego, konfliktów "
                 "reguł biznesowych (np. rezerwacja tego samego zasobu) oraz operacji "
                 "zależnych kolejnością. Wniosek: trzeba jawnie zaprojektować model konfliktów i "
                 "trwałą kolejkę z ponawianiem; milczące „ostatni wygrywa” gubi dane bez śladu."
             ),
             expect="""UUID od klienta, znaczniki wersji i kolejka zmian; jawne reguły scalania i przypadki wymagające decyzji użytkownika.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: konflikt, kolizj, rozbieżn, rozbiezn, dwóch wersji, dwoch wersji, sprzeczn.""")
]


def fill() -> None:
    register(_T)
