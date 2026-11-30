# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wcf-u-uwierzytelnianie-i-uprawnienia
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""wcf-u-uwierzytelnianie-i-uprawnienia — WCF: każdy klient może wywołać każdą operację

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wcf-u-uwierzytelnianie-i-uprawnienia", domain="wcf", level=6,
             tags=["statyczna"],
             title="WCF: każdy klient może wywołać każdą operację",
             prompt=(
                 "Usługa ufa, że jeśli klient się zalogował, to wszystko mu wolno. Opisz, jak "
                 "wprowadzić kontrolę uprawnień i gdzie popełnia się przy tym najczęstsze błędy."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["uwierzytelnien", "tożsamośc", "tozsamosc", "zalogowan", "certyfikat", "token"],
                 ["uprawnie", "autoryzacj", "rol", "polityk", "zakres", "operacj"],
                 ["danych", "rekord", "zasob", "właściciel", "wlasciciel", "przysługuj", "przysluguj"],
                 ["sprawdz", "weryfikacj", "na serwerze", "nigdy nie ufa", "decyzj", "centraln"],
                 ["dziennik", "log", "audyt", "ślad", "slad", "monitor"],
             ]),
             solution=(
                 "UWIERZYTELNIENIE mówi, KIM jest wołający, ale AUTORYZACJA musi zdecydować, czy "
                 "wolno mu wykonać tę OPERACJĘ na TYCH DANYCH — i to za każdym razem, PO STRONIE "
                 "SERWERA. Model: role albo polityki na poziomie operacji plus sprawdzanie "
                 "WŁAŚCICIELA/PRZYSŁUGUJĄCEGO ZAKRESU na poziomie REKORDU (samo „zalogowany” nie "
                 "wystarcza; identyfikator z żądania nie może decydować o dostępie). Decyzja w "
                 "JEDNYM CENTRALNYM miejscu, nie rozsiana po metodach w postaci powtarzanych "
                 "warunków. Najczęstsze błędy: sprawdzanie uprawnień tylko w interfejsie, "
                 "ufanie identyfikatorowi przysłanemu przez klienta, brak kontroli na poziomie "
                 "rekordu (dostęp do cudzych danych przy poprawnym żądaniu), „ukrywanie” akcji w "
                 "UI zamiast blokady po stronie usługi, oraz brak DZIENNIKA/AUDYTU, przez co nie "
                 "wiadomo, kto co zrobił. Do tego zasada najmniejszych uprawnień dla samej usługi "
                 "względem bazy."
             ),
             expect="""Autoryzacja per operacja i per rekord po stronie usługi, centralna decyzja, audyt; typowe błędy: zaufanie ID klienta.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: uwierzytelnien, tożsamośc, tozsamosc, zalogowan, certyfikat, token.""")
]


def fill() -> None:
    register(_T)
