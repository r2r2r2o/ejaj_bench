# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=webforms-u-bledy-i-doswiadczenie
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=infra_chmura_devops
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
"""webforms-u-bledy-i-doswiadczenie — WebForms: użytkownicy widzą techniczne błędy, wsparcie nie ma danych

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="webforms-u-bledy-i-doswiadczenie", domain="webforms", level=6,
             tags=["statyczna"],
             title="WebForms: użytkownicy widzą techniczne błędy, wsparcie nie ma danych",
             prompt=(
                 "Po awarii użytkownik widzi stronę z technicznym opisem, a wsparcie nie potrafi "
                 "powiązać zgłoszeń z konkretnym zdarzeniem. Opisz, jak to uporządkować po obu "
                 "stronach: co pokazać użytkownikowi, co zapisać i po czym wsparcie ma odnaleźć "
                 "zdarzenie w zapisach. Opisz też, co ma zawierać komunikat dla użytkownika i po "
                 "czym powiązać go z wpisem technicznym."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["przyjazn", "zrozumia", "krótk", "krotk"],
                 ["szczegół", "szczegol", "wewnętrzn", "wewnetrzn", "wyciek", "ujawnia"],
                 ["identyfikator", "numer", "korelacj", "odniesien"],
                 ["dziennik", "log", "pełn", "peln", "stos", "kontekst"],
                 ["powiązan", "powiazan", "wyszukan", "odtworzen", "odnale"],
             ]),
             solution=(
                 "Rozdzielić dwa światy: UŻYTKOWNIK ma dostać KRÓTKI, ZROZUMIAŁY KOMUNIKAT i "
                 "IDENTYFIKATOR zdarzenia (NUMER/KOD do podania w ZGŁOSZENIU), a TECHNICZNE "
                 "SZCZEGÓŁY — STOS, KONTEKST, parametry — mają trafić wyłącznie do DZIENNIKA. To "
                 "chroni przed WYCIEKIEM informacji wewnętrznych i jednocześnie daje WSPARCIU "
                 "punkt zaczepienia: po IDENTYFIKATORZE można ODTWORZYĆ PEŁNY zapis, znaleźć "
                 "POWIĄZANE zdarzenia i WYSZUKAĆ przyczynę. Wdrożenie: jeden mechanizm obsługi "
                 "błędów dla całej aplikacji, spójny format zapisu z KORELACJĄ, komunikaty "
                 "pogrupowane według przyczyn (nie „wystąpił błąd” do wszystkiego), oraz test "
                 "sytuacji awaryjnych. Wniosek: dobry komunikat mówi, co zrobić, a dobry zapis "
                 "mówi, co się stało — nigdy odwrotnie."
             ),
             expect="""Użytkownik: krótki komunikat z identyfikatorem; szczegóły w dzienniku z korelacją, jeden mechanizm obsługi błędów.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: powiązan, powiazan, wyszukan, odtworzen, odnale.""")
]


def fill() -> None:
    register(_T)
