# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=crypto-h-losowosc-klucza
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
"""crypto-h-losowosc-klucza — Kryptografia: klucz wygenerowany generatorem, który da się przewidzieć

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="crypto-h-losowosc-klucza", domain="kryptografia", level=4,
             tags=["edge", "statyczna"],
             title="Kryptografia: klucz wygenerowany generatorem, który da się przewidzieć",
             prompt=(
                 "Klucz sesji był generowany funkcją dostępną w standardowej bibliotece języka, "
                 "a mimo to daje się odtworzyć. Wyjaśnij, jak to możliwe, i czym różnią się dwa "
                 "rodzaje generatorów."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["przewidywaln", "deterministyczn", "ziarn", "ziarno", "seed", "ten sam ciąg", "ten sam ciag"],
                 ["kryptograficzn", "bezpieczn", "siln", "cryptographic", "csprng", "szyfrow"],
                 ["statystyczn", "symulacj", "losow", "rozkład", "rozklad", "tabela"],
                 ["entropi", "źródł", "zrodl", "systemow", "sprzętow", "sprzetow", "urządzen", "urzadzen"],
             ]),
             solution=(
                 "Są dwa rodzaje generatorów. Zwykły generator LICZB LOSOWYCH dba tylko o to, "
                 "żeby ciąg wyglądał STATYSTYCZNIE dobrze — jest DETERMINISTYCZNY i po znajomości "
                 "ZIARNA (albo stanu wewnętrznego) daje TEN SAM CIĄG, więc klucz da się "
                 "PRZEWIDZIEĆ. Kryptograficznie bezpieczny generator dodatkowo zakłada, że nie da "
                 "się odróżnić wyjścia od losowego bez znajomości stanu, i czerpie ENTROPię z "
                 "ŹRÓDŁA systemowego. Reguła: każdy klucz, sól, nonce i identyfikator sesji "
                 "pochodzi wyłącznie z generatora KRYPTOGRAFICZNIE BEZPIECZNEGO; zwykły nadaje "
                 "się do symulacji, gier i rozkładania obciążenia, nigdy do tajemnic."
             ),
             expect="""Zwykły generator jest deterministyczny i przewidywalny ze znanym ziarnem; klucze z generatora kryptograficznego.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: statystyczn, symulacj, losow, rozkład, rozklad, tabela, entropi, źródł, zrodl, systemow, sprzętow, sprzetow, urządzen, urzadzen.""")
]


def fill() -> None:
    register(_T)
