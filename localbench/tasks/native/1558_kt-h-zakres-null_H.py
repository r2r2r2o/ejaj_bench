# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=kt-h-zakres-null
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
"""kt-h-zakres-null — Kotlin: zmienna nigdy nie jest pusta, a kod i tak się wywala

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="kt-h-zakres-null", domain="kotlin", level=4,
             tags=["edge"],
             title="Kotlin: zmienna nigdy nie jest pusta, a kod i tak się wywala",
             prompt=(
                 "Kod pobiera wartość z kolekcji par klucz-wartość i wywołuje na niej metodę, "
                 "choć typ jest niepusty. Uruchomienie kończy się błędem braku wartości. "
                 "Wyjaśnij, jak to możliwe, i jak pobierać elementy bez tej pułapki."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["java", "międzyoperacyjn", "miedzyoperacyjn", "platformow", "z zewnątrz", "innego języka"],
                 ["null", "pust", "brak wartości", "brak wartosci"],
                 ["get", "indeks", "operator", "nawias", "klucz nie istnieje", "brak klucza"],
                 ["getorelse", "getvalue", "contains", "sprawdzaj", "sprawdzenie obecnoś", "sprawdzenie obecnos", "wartość zastępcz", "wartosc zastepcz"],
             ]),
             solution=(
                 "Jedna możliwość to typ PLATFORMOWY z JAVY, który może wnieść null "
                 "mimo pozornie niepustego typu. Nie wynika to jednak jednoznacznie "
                 "z opisu. W zwykłej kotlinowej mapie operator GET zwraca V?, gdy "
                 "brak KLUCZA zwróci null; kompilator wymaga obsługi wartości nullable. "
                 "Można użyć bezpiecznego wywołania, GETORELSE lub GETVALUE "
                 "(które dla brakującego klucza zgłasza wyjątek)."
             ),
             expect="""Map.get zwraca V?; typ platformowy Javy to osobna możliwa przyczyna.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: null, pust, brak wartości, brak wartosci, getorelse, getvalue, contains, sprawdzaj, sprawdzenie obecnoś, sprawdzenie obecnos, wartość zastępcz, wartosc zastepcz.""")
]


def fill() -> None:
    register(_T)
