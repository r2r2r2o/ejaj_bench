# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=nh-v-kaskada-usuwania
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
"""nh-v-kaskada-usuwania — NHibernate: usunięcie rodzica zostawia osierocone wiersze

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="nh-v-kaskada-usuwania", domain="nhibernate", level=5,
             tags=["statyczna"],
             title="NHibernate: usunięcie rodzica zostawia osierocone wiersze",
             prompt=(
                 "Po usunięciu obiektu nadrzędnego w magazynie zostają powiązane wiersze, które "
                 "nie mają już rodzica, a część zapytań zwraca błędy. Wyjaśnij, jak warstwa "
                 "powinna propagować operacje na powiązania i jak to ustawić świadomie."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["kaskad", "cascade", "przeniesienie", "propagacj", "operacj na powiązan"],
                 ["usunięci", "usuniec", "delet", "osieroc", "sieroc", " wiszą", "wisza", "wisi"],
                 ["klucz obcy", "ograniczen", "constraint", "integralnośc", "integralnos", "baza", "wymusz"],
                 ["właściciel", "wlasciciel", "silna zależnośc", "silna zaleznosc", "kompozycj", "strong"],
             ]),
             solution=(
                 "Kaskada to decyzja o PROPAGACJI operacji z obiektu nadrzędnego na POWIĄZANE. "
                 "Bez niej usunięcie rodzica zostawia wiersze OSIEROCONE (wiszące), a baza albo "
                 "je odrzuci przez KLUCZ OBCY, albo pozwoli im istnieć. Ustawienie musi wynikać z "
                 "modelu: jeśli obiekt jest CZĘŚCIĄ całości (silna ZALEŻNOŚĆ, kompozycja), "
                 "kaskadowe USUNIĘCIE jest właściwe; jeśli powiązanie jest luźne, lepiej "
                 "wyłączyć kaskadę i świadomie obsłużyć powiązania przed usunięciem. Ważne: "
                 "kaskada działa w pamięci kontekstu, a OGRANICZENIA w samej bazie działają "
                 "niezależnie — dla bezpieczeństwa dane powinny być spójne na poziomie bazy, bo "
                 "aplikacja nie jest jedynym klientem. Nigdy nie zostawiać domyślnego zachowania "
                 "bez decyzji."
             ),
             expect="Kaskada propaguje operacje; osierocone wiersze łamią klucz obcy. Silna zależność kaskaduje, luźna obsługiwana ręcznie.")
]


def fill() -> None:
    register(_T)
