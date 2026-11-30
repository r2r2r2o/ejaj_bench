# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=crypto-u-zarzadzanie-kluczami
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
"""crypto-u-zarzadzanie-kluczami — Kryptografia: klucze w konfiguracji, rotacja nigdy

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="crypto-u-zarzadzanie-kluczami", domain="kryptografia", level=6,
             title="Kryptografia: klucze w konfiguracji, rotacja nigdy",
             prompt=(
                 "Aplikacja trzyma klucze szyfrujące w plikach konfiguracyjnych, nikt ich nie "
                 "rotuje, a jeden wyciek oznacza odczyt wszystkich danych. Opisz docelowy model "
                 "zarządzania kluczami i etapy dojścia do niego."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["magazyn", "sejf", "vault", "kms", "hsm", "usługa zarządzan", "usluga zarzadzan", "klucz główn", "klucz glown"],
                 ["rotacj", "wymian", "okres", "cykliczn", "harmonogram", "wersjonowan", "wersjonowanie"],
                 ["kopert", "owijan", "opakowan", "wrapped", "klucz danych", "data key", "dew"],
                 ["uprawnie", "rol", "dostęp", "dostep", "najmniejsz", "least", "rozdziel", "separacj"],
                 ["ponowne szyfrowanie", "przeszyfrow", "migracj", "stare klucze", "starych klucz", "zgodn", "kompatybiln"],
             ]),
             solution=(
                 "Cel: klucze nie leżą w konfiguracji, a ich życie ma plan. Model: (1) KLUCZ "
                 "GŁÓWNY (master) trzymany w SEJFIE/HSM/KMS i nigdy nie opuszcza usługi — do "
                 "szyfrowania danych używa się kluczy DANYCH, które są OPAKOWANE (koperta) "
                 "kluczem głównym; (2) ROTACJA według HARMONOGRAMU i po zdarzeniu, z "
                 "WERSJONOWANIEM, żeby stare dane dało się odczytać; (3) udostępnianie przez "
                 "UPRAWNIENIA według NAJMNIEJSZEGO dostępu, z ROZDZIELENIEM ról (kto może "
                 "szyfrować, kto odszyfrowywać); (4) ślad AUDYTOWY każdego użycia klucza. Etapy "
                 "dojścia: najpierw wynieść sekrety z plików do sejfu (bez zmiany algorytmu), "
                 "potem wprowadzić klucze danych i kopertę, następnie rotację z "
                 "WERSJONOWANIEM (nowe dane nowym kluczem, stare odczytywane starym), a na końcu "
                 "PRZESZYFROWANIE starych danych w tle i wygaszenie starych kluczy. Uwaga: "
                 "rotacja bez możliwości odczytu starych danych to katastrofa, więc wygaszanie "
                 "idzie ostatnie i po weryfikacji; kopie zapasowe trzeba traktować jak dane "
                 "zaszyfrowane tym samym kluczem."
             ),
             expect="Klucz główny w KMS/HSM, kopertowe klucze danych, rotacja z wersjonowaniem, uprawnienia; etapy migracji.")
]


def fill() -> None:
    register(_T)
