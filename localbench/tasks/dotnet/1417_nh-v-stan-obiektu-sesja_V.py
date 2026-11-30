# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=nh-v-stan-obiektu-sesja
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
"""nh-v-stan-obiektu-sesja — NHibernate: zmiana pola nie trafia do bazy, choć nie było zapisu

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="nh-v-stan-obiektu-sesja", domain="nhibernate", level=5,
             tags=["statyczna"],
             title="NHibernate: zmiana pola nie trafia do bazy, choć nie było zapisu",
             prompt=(
                 "Zmiana właściwości na obiekcie pobranym z sesji trafia do bazy bez jawnego "
                 "zapisu, a w innym miejscu ta sama zmiana nie trafia wcale. Wyjaśnij, na jakiej "
                 "zasadzie warstwa decyduje o zapisie."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["brudn", "dirty", "brud", "zmienion", "śledzi", "sledzi", "obserwuje"],
                 ["automatyczn", "flush", "wysyła", "wysyla", "na końcu", "przed zatwierdzeniem", "przed zatwierdzeniem"],
                 ["stan", "zarządzan", "zarzadzan", "trwały", "trwaly", "odłączon", "odlaczon", "poza sesj"],
                 ["obiekt", "kopia", "nie jest śledzon", "nie jest sledzon", "nowa instancja", "odetnij", "odcięty", "odciety"],
             ]),
             solution=(
                 "Obiekty w sesji są ZARZĄDZANE: warstwa ŚLEDZI stan pól i przy opróżnieniu "
                 "bufora (FLUSH) — automatycznie przed zatwierdzeniem transakcji — wysyła "
                 "AKTUALIZACJĘ dla obiektów uznanych za ZMIENIONE (brudne). Dlatego zmiana "
                 "trafia bez jawnego zapisu. W drugim przypadku obiekt nie był ŚLEDZONY: powstał "
                 "poza sesją (ODŁĄCZONY), był KOPIĄ albo nową instancją o tym samym "
                 "identyfikatorze, więc warstwa nie wie o zmianie i nic nie wysyła. Wniosek: "
                 "trzeba wiedzieć, w jakim STANIE jest obiekt — zarządzany, odłączony, usunięty "
                 "— i albo pracować w granicach sesji, albo jawnie dołączać/scalać obiekty. "
                 "Zależność od automatycznego zapisu bez zrozumienia tego mechanizmu to typowe "
                 "źródło „zmiana raz działa, raz nie”."
             ),
             expect="""Śledzenie stanu i flush przed zatwierdzeniem; obiekt odłączony nie jest śledzony i zmiana przepada.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: brudn, dirty, brud, zmienion, śledzi, sledzi, obserwuje.""")
]


def fill() -> None:
    register(_T)
