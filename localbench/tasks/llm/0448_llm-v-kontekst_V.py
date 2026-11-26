"""llm-v-kontekst — LLM: okno kontekstu a pamięć (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="llm-v-kontekst", domain="llm", difficulty=4, tags=["statyczna"],
             title="LLM: okno kontekstu a pamięć (very hard)",
             prompt=(
                 "Użytkownik mówi: „model ma 128k kontekstu, więc pamięta całą naszą "
                 "rozmowę”.\n"
                 "a) Co dokładnie znaczy okno kontekstu?\n"
                 "b) Co się dzieje z tekstem po przekroczeniu limitu?\n"
                 "c) Dlaczego model nie „pamięta” między sesjami?\n"
                 "d) Czym jest „lost in the middle”?"
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["token", "żeton", "zeton"],
                 ["okno", "kontekst", "limit"],
                 ["obcię", "obcie", "ucię", "ucie", "usunię", "usunie", "podsumowani"],
                 ["bezstanow", "bez stanu", "stateless", "nie przechowuje", "wagi"],
                 ["środk", "srodk", "początk", "poczatk", "uwag"],
             ]),
             solution=(
                 'a) Okno kontekstu to maksymalna liczba TOKENÓW, które model widzi '
                 'naraz (prompt + odpowiedź) — nie jest to pamięć trwała.\n'
                 'b) Po przekroczeniu limitu najstarsze fragmenty są obcinane (ucięte) lub '
                 'podsumowywane; model ich po prostu nie widzi.\n'
                 'c) Model jest bezstanowy (stateless) — między sesjami nie przechowuje '
                 'niczego; „pamięć” to zwykle wklejanie historii do promptu.\n'
                 'd) „Lost in the middle”: informacje w środku długiego kontekstu są '
                 'wykorzystywane gorzej niż na początku i końcu.'
             ),
             expect="Tokeny naraz; obcinanie; bezstanowy; lost in the middle.")
]


def fill() -> None:
    register(_T)
