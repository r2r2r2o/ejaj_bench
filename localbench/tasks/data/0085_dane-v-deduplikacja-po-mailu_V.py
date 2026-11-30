# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=dane-v-deduplikacja-po-mailu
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
"""dane-v-deduplikacja-po-mailu — Dane: 12 000 duplikatów, których nie widać (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="dane-v-deduplikacja-po-mailu", domain="dane",
             level=5,
             title="Dane: 12 000 duplikatów, których nie widać (V)",
             prompt=(
                 "Baza ma 50 000 klientów. Zespół chce usunąć duplikaty po adresie e-mail i "
                 "używa porównania dokładnego. Po czyszczeniu zostało 44 000 rekordów, ale "
                 "kampania nadal wysyła podwójne wiadomości do 3 000 osób. Zgadnij, dlaczego "
                 "dokładne porównanie nie wystarczyło, i podaj, co trzeba zrobić."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["wielk", "wielkie litery", "wielkich liter", "uppercase", "lower"],
                 ["spacj", "biał", "bial", "trim", "wiodąc", "wiodac"],
                 ["normalizacj", "znormalizow", "ujednolic", "kanoniczn"],
                 ["plus", "+", "alias", "kropk", "gmail", "domena"],
                 ["na wejściu", "na wejsciu", "przy zapisie", "przy zapisie", "w bazie",
                  "ograniczeni", "unikaln", "unique"],
             ]),
             solution=(
                 "Adresy różnią się tym, czego oko nie widzi: WIELKOŚCIĄ LITER (Jan@Example.com "
                 "vs jan@example.com — część serwerów rozróżnia, ale dla klienta to ten sam "
                 "człowiek), SPACJAMI i znakami niewidocznymi (trim, spacje w środku, "
                 "niełamliwe), znakiem PLUS z ALIASEM (jan+news@example.com to w Gmailu ta "
                 "sama skrzynka), KROPKAMI w części lokalnej (jan.kowalski@ a jankowalski@ w "
                 "Gmailu to samo) oraz IDENTYCZNOŚCIĄ DOMENY (example.com vs example.com. z "
                 "kropką końcową, aliasy domen). Porównanie dokładne widzi te adresy jako "
                 "różne, choć to jedna osoba — stąd resztka duplikatów. Rozwiązanie: "
                 "NORMALIZACJA do postaci KANONICZNEJ przed porównaniem (lower, trim, "
                 "usunięcie aliasu po plusie i kropek w części lokalnej dla znanych domen), a "
                 "potem deduplikacja po znormalizowanym kluczu i zapisanie go w osobnej "
                 "kolumnie z OGRANICZENIEM UNIKALNOŚCI. Najważniejsze: normalizacja musi "
                 "działać NA WEJŚCIU przy każdym zapisie, inaczej duplikaty wrócą po tygodniu. "
                 "Uwaga na odwagę: usuwanie rekordów po znormalizowanym adresie wymaga "
                 "zachowania historii zamówień — lepiej scalić konta niż kasować."
             ),
             expect="Wielkość liter, spacje, alias +, kropki w Gmailu, kropka w domenie; "
                    "normalizacja do klucza kanonicznego i unikalność przy zapisie.")
]


def fill() -> None:
    register(_T)
