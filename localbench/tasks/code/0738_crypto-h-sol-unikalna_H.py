# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=crypto-h-sol-unikalna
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
"""crypto-h-sol-unikalna — Kryptografia: hasła w bazie łamane hurtowo mimo soli

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="crypto-h-sol-unikalna", domain="kryptografia", level=4,
             tags=["edge", "statyczna"],
             title="Kryptografia: hasła w bazie łamane hurtowo mimo soli",
             prompt=(
                 "Baza haseł ma sól, a mimo to po wycieku większość haseł udało się złamać w "
                 "godzinę. Wyjaśnij, gdzie popełniono błąd, i jak dobierać parametry funkcji "
                 "przetwarzającej hasło."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["wspóln", "wspoln", "jedna sól", "ta sama sól", "stała sól", "stala sol", "globaln"],
                 ["unikaln", "osobn", "per użytkownik", "per uzytkownik", "losow", "przypadkow"],
                 ["wolna", "kosztown", "iteracj", "round", "obciążen", "obciazen", "pamięci", "pamieci", "czas"],
                 ["ardzo szybk", "sha256", "sha-256", "md5", "szybk", "ogóln", "ogoln", "jednym przebiegu"],
             ]),
             solution=(
                 "Błąd to WSPÓLNA sól (albo stała w kodzie): przy jednej soli dla wszystkich "
                 "atakujący liczy raz i porównuje z całą bazą — sól przestaje chronić. Sól musi "
                 "być UNIKALNA i LOSOWA dla każdego wpisu, zapisana obok skrótu. Drugi błąd: "
                 "użyto SZYBKIEJ funkcji ogólnego przeznaczenia, projektowanej pod "
                 "przepustowość — a właśnie szybkość jest tym, co napastnik wykorzystuje. "
                 "Właściwe są funkcje celowo WOLNE i KOSZTOWNE: liczba ITERACJI, zużycie PAMIĘCI "
                 "i CZAS dobrane tak, by jedno sprawdzenie trwało dziesiąte części sekundy na "
                 "twoim sprzęcie; parametry zapisuje się razem z hashem i podnosi co kilka lat. "
                 "Do tego klucz pieprzu (pepper) trzymany poza bazą, żeby wyciek samej bazy nie "
                 "wystarczał."
             ),
             expect="""Wspólna sól niweluje ochronę; sól unikalna i losowa, funkcja wolna, kosztowna, z jawnymi parametrami.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: ardzo szybk, sha256, sha-256, md5, szybk, ogóln, ogoln, jednym przebiegu.""")
]


def fill() -> None:
    register(_T)
