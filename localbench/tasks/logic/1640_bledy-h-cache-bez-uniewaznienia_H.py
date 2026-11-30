# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=bledy-h-cache-bez-uniewaznienia
# verifier_kind=abstention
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""bledy-h-cache-bez-uniewaznienia — Błędy: wdrożenie na 20 minut cofa dane (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="bledy-h-cache-bez-uniewaznienia", domain="bledy",
             level=4, tags=["edge"],
             title="Błędy: wdrożenie na 20 minut cofa dane (H)",
             prompt=(
                 "Po wdrożeniu nowej wersji użytkownicy przez około 20 minut widzą stare ceny, "
                 "mimo że w bazie są nowe. Po tym czasie wszystko wraca do normy. Kolejne "
                 "wdrożenia zachowują się identycznie. Nikt nie zmieniał kodu cache’u — "
                 "analizował go kilka razy. Co się dzieje?"
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["unieważnien", "uniewaznien", "inwalidacj", "klucz cache", "klucz", "wersj"],
                 ["ttl", "czas życia", "czas zycia", "wygasa", "wygasn", "wygaśni", "wygasni"],
                 ["nowe instancj", "nowy proces", "restart", "nowej instancji", "nowych instancj"],
                 ["wersj", "deploy", "wdrożeni", "wdrozeni", "build"],
                 ["pusty", "zimn", "rozgrzan", "wypełnia", "wypelnia"],
             ]),
             solution=(
                 "Problem jest w KLUCZU CACHE, a nie w kodzie unieważniania: klucze nie zawierają "
                 "WERSJI aplikacji, więc nowe INSTANCJE po Wdrożeniu czytają wpisy zapisane przez "
                 "stare procesy. Dopóki nie minie TTL, użytkownicy widzą stare wartości; po "
                 "WYGAŚNIĘCIU wpisów wszystko wraca do normy — i dokładnie to widać w objawach. "
                 "Kod cache’u był przeglądany kilka razy, bo wygląda poprawnie: unieważnia to, o "
                 "czym wie. Nie wie natomiast, że przy wdrożeniu powstały NOWE INSTANCJE z innym "
                 "rozumieniem klucza (albo inne współdzielone źródło), a STARE wpisy zostały w "
                 "wspólnym cache’u. Poprawki: (1) włączyć do klucza numer WERSJI/BUILDA — przy "
                 "wdrożeniu zmienia się przestrzeń nazw, więc stare wpisy nie są już czytane; "
                 "(2) unieważniać cache jawnie w procesie wdrożenia (usunięcie kluczy albo "
                 "podniesienie prefiksu), zamiast czekać na TTL; (3) skrócić TTL dla danych, "
                 "które mogą się zmienić przy deployu; (4) przy wdrożeniach stopniowych — "
                 "sprawdzić, czy PUSTY/zimny cache nowej instancji nie przeciąży bazy (to "
                 "osobny problem: nagłe opróżnienie cache’u przy starcie). Zasada: cache jest "
                 "poprawny tylko wtedy, gdy jego KLUCZ obejmuje wszystko, co zmienia znaczenie "
                 "danych — w tym wersję kodu i schemat."
             ),
             expect="""Klucze bez wersji wdrożenia: nowe instancje czytają stare wpisy do wygaśnięcia TTL; dodać wersję do klucza i czyścić przy deployu.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: pusty, zimn, rozgrzan, wypełnia, wypelnia.""")
]


def fill() -> None:
    register(_T)
