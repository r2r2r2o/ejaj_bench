# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=nh-u-bufor-i-transakcje
# verifier_kind=consistency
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
"""nh-u-bufor-i-transakcje — NHibernate: dane zapisane w połowie zadania, choć transakcja padła

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="nh-u-bufor-i-transakcje", domain="nhibernate", level=6,
             tags=["statyczna"],
             title="NHibernate: dane zapisane w połowie zadania, choć transakcja padła",
             prompt=(
                 "Zadanie wsadowe przerwało się w połowie, a część zmian została w bazie, mimo "
                 "że całość miała być atomowa. Opisz, jak działa bufor zmian i jak zorganizować "
                 "przetwarzanie wsadowe, żeby było bezpieczne i wydajne."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["bufor", "flush", "opróżnien", "oproznien", "wysyłk", "wysylk", "zrzut"],
                 ["transakcj", "zatwierdzen", "commit", "granic", "zakres", "jednostk"],
                 ["parti", "porcj", "batch", "paczk", "co ile", "okres", "porcjowan"],
                 ["pamięc", "pamiec", "sterta", "obiektów w sesji", "obiektow w sesji", "czyść", "czysc", "odłączaj", "odlaczaj"],
                 ["wycofan", "rollback", "atomow", "całośc", "calosc", "albo wszystko", "kompensacj"],
             ]),
             solution=(
                 "Kluczowe rozróżnienie: BUFOR zmian jest opróżniany (FLUSH) automatycznie — "
                 "często wcześniej, niż kończy się logika — a FLUSH nie jest tym samym co "
                 "ZATWIERDZENIE. Jeśli GRANICĄ transakcji jest całe zadanie, ale bufor wysyła "
                 "zmiany wcześniej, to przerwanie bez WYCOFANIA zostawia część danych w bazie. "
                 "Bezpieczne przetwarzanie wsadowe: (1) wyraźna granica TRANSAKCJI na PARTIĘ, "
                 "nie na całość — wtedy „atomowość” dotyczy porcji, a nie całości i trzeba to "
                 "zaakceptować (albo stosować KOMPENSACJĘ); (2) po każdej partii opróżnić i "
                 "WYCZYŚCIĆ kontekst, bo inaczej rośnie PAMIĘĆ i wydłuża się czas; (3) "
                 "przywracanie po błędzie: zapisywać znacznik postępu, żeby wznowić od miejsca "
                 "przerwania; (4) dla całościowej atomowości używać jednej transakcji tylko przy "
                 "małych zbiorach — przy dużych to nie działa operacyjnie. Ważne: nie mieszać "
                 "dwóch poziomów — jeśli logika zakłada „wszystko albo nic”, porcjowanie tego nie "
                 "zapewni."
             ),
             expect="Flush nie równa się zatwierdzeniu; partia jako granica transakcji, czyszczenie kontekstu, znacznik postępu.")
]


def fill() -> None:
    register(_T)
