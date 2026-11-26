"""py-v-domyslny-argument-a-rekurencja — Python: akumulator jako argument domyślny w rekurencji (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="py-v-domyslny-argument-a-rekurencja", domain="python",
             difficulty=4,
             title="Python: akumulator jako argument domyślny w rekurencji (V)",
             prompt=(
                 "Funkcja rekurencyjna zbiera wyniki do listy przekazywanej jako argument z "
                 "wartością domyślną `[]`. Wersja, w której każdy poziom liczy wynik od nowa "
                 "przez złączenie, działa poprawnie. Po zmianie na dopisywanie elementu do "
                 "przekazanej listy i podawanie jej dalej kolejne uruchomienia zwracają dłuższe "
                 "wyniki, a różnica narasta. Wyjaśnij, co dokładnie spowodowała ta zmiana "
                 "i jak zapisać to poprawnie."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["mutable", "mutowaln", "współdzielon", "wspoldzielon", "jedna lista", "ten sam obiekt",
                  "ta sama lista"],
                 ["przy definicji", "w momencie definicji", "definicji funkcji", "dokładnie jeden",
                  "dokladnie jeden"],
                 ["append", "mutacj", "modyfikuj", "zmienia w miejscu", "w miejscu"],
                 ["nową listę", "nowa liste", "nowej listy", "kopia", "kopi", "nie mutuj"],
                 ["none", "niemutowaln", "niezmienn"],
             ]),
             solution=(
                 "Zmiana `acc + [x[0]]` na `acc.append(...)` zamieniła utworzenie NOWEJ LISTY na "
                 "MUTACJĘ istniejącej. Argument domyślny jest liczony JEDEN RAZ — w momencie "
                 "DEFINICJI funkcji — więc `[]` z nagłówka to jeden obiekt `list`, współdzielony "
                 "przez wszystkie wywołania bez podanego argumentu. `acc + [...]` tworzył NOWĄ "
                 "LISTĘ (operator + nie zmienia operandów), więc każdy poziom rekurencji "
                 "pracował na własnej kopii i oryginał zostawał pusty. `acc.append(...)` "
                 "MODYFIKUJE w miejscu (wpisuje element do TEJ SAMEJ LISTY), a ta lista jest "
                 "współdzielona między wywołaniami i między kolejnymi uruchomieniami funkcji — "
                 "stąd „coraz dłuższe listy”: każdy kolejny wynik zawiera wszystko, co zebrano "
                 "wcześniej, plus nowe elementy. To ta sama pułapka co `def f(x, acc=[])` w "
                 "każdym innym kontekście, tylko trudniejsza do zauważenia, bo w wersji z `+` "
                 "nikt jej nie widzi. Poprawki: (1) `def zbierz(x, acc=None)` i `if acc is None: "
                 "acc = []` w środku — NONE jako znacznik „nie podano”; (2) nie używać "
                 "akumulatora w ogóle: `return [x[0]] + zbierz(x[1:])` lub pętla. Zasada: "
                 "argument domyślny musi być NIEZMIENNY (None, 0, ""), a mutowalne obiekty "
                 "tworzy się w środku funkcji."
             ),
             expect="Domyślna lista tworzona raz przy definicji; append mutuje ją w miejscu. "
                    "Użyć None i utworzyć listę w środku.")
]


def fill() -> None:
    register(_T)
