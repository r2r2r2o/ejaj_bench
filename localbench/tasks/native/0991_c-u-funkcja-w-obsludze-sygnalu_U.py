# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=c-u-funkcja-w-obsludze-sygnalu
# verifier_kind=rubric_judge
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
"""c-u-funkcja-w-obsludze-sygnalu — C: printf w obsłudze sygnału zawiesza program (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="c-u-funkcja-w-obsludze-sygnalu", domain="c", level=6,
             tags=["edge"],
             title="C: printf w obsłudze sygnału zawiesza program (U)",
             prompt=(
                 "Program instaluje handler SIGINT, a w handlerze woła `printf` i `malloc`. Zwykle "
                 "działa, ale raz na jakiś czas proces zawiesza się na zawsze po pierwszym Ctrl+C. "
                 "Wyjaśnij mechanizm i podaj regułę, jak pisać handlery."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 # „async" musi być w którejś grupie — bez tego wzorzec nie przechodzi,
                 # a to jest sedno odpowiedzi (async-signal-safe)
                 ["asynchronicznie bezpieczn", "async-signal-safe", "async", "reentrant", "wielokrotn"],
                 ["przerywa program", "przerywa w", "dowolnym miejscu", "dowolnym punkcie",
                  "traci kontrol", "przerwan"],
                 ["blokad", "mutex", "zakleszcz", "deadlock", "lock"],
                 ["volatile", "sig_atomic_t", "flag", "znacznik", "zapisz"],
                 ["write", "syscall", "poza handlerem", "w pętli głównej", "w petli glownej", "pętla główna"],
             ]),
             solution=(
                 "Handler sygnału przerywa program w DOWOLNYM miejscu — także w środku `printf` albo "
                 "`malloc`, gdy trzymają wewnętrzną BLOKADĘ. Jeśli handler woła tę samą funkcję, "
                 "próbuje wziąć blokadę, którą przerwał — i ZAKLESZCZA się na zawsze. To dlatego "
                 "reguła mówi: w handlerze wolno wołać tylko funkcje ASYNC-SIGNAL-SAFE "
                 "(asynchronicznie bezpieczne, REENTRANTNE); `printf` i `malloc` NIE są. Poprawnie: "
                 "handler ustawia tylko `volatile sig_atomic_t` FLAGĘ (albo robi `write()` na "
                 "gotowym deskryptorze) i natychmiast wraca; właściwą obsługę wykonuje PĘTLA "
                 "GŁÓWNA, gdy sprawdzi flagę. Zasada jest ostra, bo awaria występuje rzadko i tylko "
                 "przy trafieniu w zły moment — dokładnie jak przy każdym błędzie współbieżności."
             ),
             expect="Handler przerywa w środku printf/malloc trzymających blokadę → zakleszczenie; "
                    "tylko async-signal-safe; volatile sig_atomic_t flag + obsługa w pętli głównej.")
]


def fill() -> None:
    register(_T)
