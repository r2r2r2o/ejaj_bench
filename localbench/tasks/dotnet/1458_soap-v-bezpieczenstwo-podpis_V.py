# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=soap-v-bezpieczenstwo-podpis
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""soap-v-bezpieczenstwo-podpis — SOAP: potwierdzenie nadawcy i niezmienności przekazu

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="soap-v-bezpieczenstwo-podpis", domain="soap", level=5,
             tags=["statyczna"],
             title="SOAP: potwierdzenie nadawcy i niezmienności przekazu",
             prompt=(
                 "Wymagane jest, aby odbiorca mógł potwierdzić, że przekaz nie został podmieniony "
                 "i że pochodzi od nadawcy. Wyjaśnij, co dokładnie trzeba zabezpieczyć i na czym "
                 "opiera się to potwierdzenie."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["podpis", "signature", "podpisywan", "sygnatur", "integralnośc", "integralnos", "naruszen"],
                 ["szyfrowan", "szyfruj", "poufnośc", "poufnos", "zaszyfrow", "tresc"],
                 ["klucz", "certyfikat", "para kluczy", "prywatn", "publiczn", "zaufan"],
                 ["nagłów", "naglow", "kopert", "element", "zakres", "obejmuje", "część", "czesc"],
             ]),
             solution=(
                 "Potwierdzenie opiera się na PODPISIE cyfrowym: nadawca liczy skrót wskazanego "
                 "ZAKRESU komunikatu i podpisuje go swoim kluczem PRYWATNYM, a odbiorca weryfikuje "
                 "kluczem PUBLICZNYM z CERTYFIKATU, który musi być ZAUFANY. To daje "
                 "INTEGRALNOŚĆ (wykrycie NARUSZENIA treści) i tożsamość nadawcy. Trzeba jawnie "
                 "ustalić, co PODPIS OBEJMUJE — ELEMENTY ciała, fragment KOPERTY czy także "
                 "NAGŁÓWKI (znacznik czasu, identyfikator); podpis części komunikatu nie chroni "
                 "reszty, a podpisanie nagłówków wymaga ich złożenia przed podpisaniem. "
                 "POUFNOŚĆ to osobna sprawa: SZYFROWANIE (części lub całości) chroni TREŚĆ przed "
                 "podsłuchem i wymaga klucza odbiorcy — podpis sam nie ukrywa danych. Typowe "
                 "błędy: podpisywanie tylko wybranych pól, brak weryfikacji łańcucha zaufania, "
                 "wygasłe CERTYFIKATY i ponowne użycie podpisu (replay), dlatego do podpisu dołącza "
                 "się znacznik czasu i unikalny identyfikator."
             ),
             expect="Podpis cyfrowy na jawnie wskazanym zakresie, weryfikacja certyfikatu, szyfrowanie osobno dla poufności.")
]


def fill() -> None:
    register(_T)
