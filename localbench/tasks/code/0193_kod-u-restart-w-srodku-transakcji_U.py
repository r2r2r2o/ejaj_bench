# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=kod-u-restart-w-srodku-transakcji
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_python_dane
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
"""kod-u-restart-w-srodku-transakcji — Kod: restart procesu w środku transakcji (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="kod-u-restart-w-srodku-transakcji", domain="kod", level=6, tags=["edge"],
             title="Kod: restart procesu w środku transakcji (U)",
             prompt=(
                 "Usługa płatnicza pobiera zadanie z kolejki, otwiera transakcję w bazie, woła "
                 "zewnętrzne API płatności i dopiero potem zatwierdza transakcję. Przy restarcie "
                 "procesu w najgorszym momencie zdarzają się podwójne obciążenia. Wyjaśnij "
                 "mechanizm i zaprojektuj poprawne rozwiązanie."
             ),
             max_tokens=1200,
             evaluator=must_have([
                 ["idempotencj", "idempotentn", "klucz idempotentno", "klucz idempotencji"],
                 ["dokładnie raz", "dokladnie raz", "co najmniej raz", "co najmniej raz", "at least once",
                  "exactly once", "powtórz", "powtorz"],
                 ["zewnętrzn", "zewnetrzn", "api", "dostawc", "nie uczestniczy", "nie bierze udziału",
                  "poza transakcj"],
                 ["commit", "zatwierdz", "potwierdzen", "stan pośredni", "stan posredni", "zapis stanu"],
                 ["rekoncyliacj", "uzgodnien", "sprawdź stan", "sprawdz stan", "odpyta", "polling",
                  "webhook", "saga", "kompensacj"],
             ]),
             solution=(
                 "Transakcja bazodanowa NIE OBEJMUJE zewnętrznego API — dostawca płatności nie "
                 "bierze udziału w commicie, więc nie da się mieć „dokładnie raz” jednym "
                 "mechanizmem. Restart po udanym obciążeniu, a przed COMMIT lokalnym, powoduje "
                 "powtórzenie kroku: komunikat wraca do kolejki (co najmniej raz, AT LEAST ONCE) "
                 "i płatność idzie drugi raz. Poprawne rozwiązanie: (1) KLUCZ IDEMPOTENTNOŚCI "
                 "wysyłany do dostawcy — ten sam klucz przy POWTÓRZENIU nie tworzy drugiej "
                 "płatności; (2) ZAPIS STANU POŚREDNIEGO w bazie (status „wysłano, czekam”) "
                 "w osobnym commicie PRZED lub ZARAZ PO wywołaniu, z identyfikatorem żądania; "
                 "(3) REKONCILIACJA: po restarcie sprawdź stan u dostawcy (odpytanie/po IDEMPOTENCJI) "
                 "i dopiero potem dokończ lub wycofaj; (4) wzorce SAGA albo KOMPENSACJA, gdy krok "
                 "jest wieloetapowy. Kluczowe: system jest projektowany na POWTÓRZENIA, a nie na "
                 "wiarę, że restart się nie zdarzy."
             ),
             expect="""API poza transakcją → brak exactly-once; klucz idempotentności, zapis stanu pośredniego, rekoncyliacja po restarcie, saga/kompensacja.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: dokładnie raz, dokladnie raz, co najmniej raz, co najmniej raz, at least once, exactly once, powtórz, powtorz.""")
]


def fill() -> None:
    register(_T)
