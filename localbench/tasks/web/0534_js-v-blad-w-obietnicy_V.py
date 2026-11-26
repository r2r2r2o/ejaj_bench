"""js-v-blad-w-obietnicy — JavaScript: błąd w łańcuchu obietnic ginie bez śladu

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="js-v-blad-w-obietnicy", domain="javascript", difficulty=4,
             tags=["statyczna"],
             title="JavaScript: błąd w łańcuchu obietnic ginie bez śladu",
             prompt=(
                 "Fragment zgłasza wyjątek, ale nic nie trafia do konsoli ani do logów; inne "
                 "błędy widać normalnie. Wyjaśnij, gdzie ten wyjątek się zatrzymuje, i jak "
                 "zbudować obsługę, która nie gubi żadnego przypadku."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["obietnic", "promise", "łańcuch", "lancuch", "then", "await"],
                 ["odrzucen", "odrzucon", "reject", "nieobsłużon", "nieobsluzon", "unhandled"],
                 ["catch", "przechwyc", "przechwycen", "dopisz obsług", "dopisz obslug", "try"],
                 ["synchroniczn", "asynchroniczn", "poza łańcuchem", "poza lancuchem", "połknięty", "polkniety", "przepada"],
             ]),
             solution=(
                 "Odrzucenie OBietnicy, którego nikt nie obsłużył, nie jest zwykłym wyjątkiem — "
                 "zostaje zapisane na obiekcie i zgłoszone dopiero jako NIEobsłużone "
                 "odrzucenie, często poza stosem, czasem bez logu. Drugi przypadek: wyjątek "
                 "SYNCHRONICZNY rzucony w funkcji przekazanej do then trafia do ODRZUCENIA "
                 "łańcucha, więc bez CATCH znika. Trzeci: funkcja asynchroniczna bez await "
                 "tworzy ODRZUCENIE, którego nikt nie podpiął. Praktyka: zawsze kończyć łańcuch "
                 "obsługą, w kodzie asynchronicznym używać TRY z await, a na poziomie procesu "
                 "podpiąć globalny handler nieobsłużonych odrzuceń, żeby awaria była widoczna. "
                 "Zwracać uwagę, żeby w CATCH nie rzucać ponownie bez logowania."
             ),
             expect="Nieobsłużone odrzucenie poza łańcuchem; zamykać łańcuch catch, try z await, handler globalny.")
]


def fill() -> None:
    register(_T)
