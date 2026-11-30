# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=crypto-u-para-kluczy-aplikacji
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=algorytmy_struktury_krypto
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
"""crypto-u-para-kluczy-aplikacji — Kryptografia: jeden klucz do wszystkiego w całej aplikacji

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="crypto-u-para-kluczy-aplikacji", domain="kryptografia", level=6,
             title="Kryptografia: jeden klucz do wszystkiego w całej aplikacji",
             prompt=(
                 "Wszystkie dane w systemie są szyfrowane tym samym kluczem, także kopie "
                 "zapasowe i logi. Zaproponuj podział kluczy według celu i wskaż, co się psuje "
                 "przy ich współdzieleniu."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["cel", "przeznaczen", "kontekst", "domena", "użycie", "uzycie", "funkcj"],
                 ["oddzieln", "osobn", "rozdziel", "separacj", "dedykowan", "per"],
                 ["kopia", "backup", "archiwum", "log", "inny klucz", "inne klucze"],
                 ["odczyt", "uprawnie", "dostęp", "dostep", "krąg", "krag", "kompromitacj", "wyciek"],
                 ["wersj", "identyfikator klucza", "który klucz", "ktory klucz", "nagłówek", "naglowek", "metadan"],
             ]),
             solution=(
                 "Podział idzie według CELU i KRĘGU DOSTĘPU: osobne klucze dla danych w spoczynku, "
                 "dla KOPII i archiwum, dla LOGÓW, dla transmisji i dla danych wyeksportowanych. "
                 "Przyczyny: (1) kompromitacja jednego klucza ogranicza skutki do jednego "
                 "zastosowania; (2) UPRAWNIENIA można rozdzielić — zespół od kopii nie musi "
                 "czytać danych produkcyjnych; (3) ROTACJA jednego celu nie wymusza "
                 "przeszyfrowania wszystkiego; (4) różne okresy życia — logi i kopie żyją dłużej "
                 "niż dane bieżące, więc wymagają innych horyzontów. Co się psuje przy "
                 "współdzieleniu: jeden WYCIEK kładzie cały system, nie da się zawęzić "
                 "UPRAWNIEŃ, każda rotacja to migracja wszystkiego, a kopia zapasowa staje się "
                 "pełnym dostępem do danych. Wdrożenie wymaga oznaczania, KTÓRYM kluczem "
                 "zaszyfrowano dany obiekt (IDENTYFIKATOR/WERSJA w NAGŁÓWKU albo METADANYCH), "
                 "inaczej odczyt po rotacji nie znajdzie właściwego klucza."
             ),
             expect="""Osobne klucze per cel i krąg dostępu; jeden klucz kładzie wszystko przy wycieku, utrudnia rotację i uprawnienia.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: kopia, backup, archiwum, log, inny klucz, inne klucze, wersj, identyfikator klucza, który klucz, ktory klucz, nagłówek, naglowek, metadan.""")
]


def fill() -> None:
    register(_T)
