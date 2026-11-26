"""soap-v-bezpieczenstwo-podpis — SOAP: potwierdzenie nadawcy i niezmienności przekazu

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="soap-v-bezpieczenstwo-podpis", domain="soap", difficulty=4,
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
