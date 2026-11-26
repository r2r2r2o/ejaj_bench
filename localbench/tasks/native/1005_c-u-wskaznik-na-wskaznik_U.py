"""c-u-wskaznik-na-wskaznik — C: funkcja nie zmienia wskaźnika wołającego (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="c-u-wskaznik-na-wskaznik", domain="c",
             difficulty=5,
             title="C: funkcja nie zmienia wskaźnika wołającego (U)",
             prompt=(
                 "Funkcja `void alokuj(char **p) { p = malloc(10); }` wywołana jako "
                 "`alokuj(&bufor)` nie zmienia `bufor` — zostaje NULL. Wersja z `*p = malloc(10)` "
                 "działa. Wyjaśnij różnicę i powiedz, w jakim przypadku nawet druga wersja "
                 "będzie miała ten sam problem."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["kopia", "kopię", "kopi", "lokaln", "własn", "wlasn"],
                 ["adres", "wartość wskaźnika", "wartosc wskaznika", "zmienna lokalna"],
                 ["dereferencj", "wyłuskan", "wyluskan", "gwiazdk"],
                 ["poziom", "pośrednictw", "posrednictw", "o poziom wyżej", "poziom wyżej"],
                 ["adres wskaźnika", "wskaźnik do wskaźnika", "wskaznik do wskaznika", "&bufor"],
             ]),
             solution=(
                 "Parametr `char **p` jest przekazywany PRZEZ WARTOŚĆ — funkcja dostaje KOPIĘ "
                 "wskaźnika. Przypisanie `p = malloc(10)` zmienia tylko tę LOKALNĄ KOPIĘ; "
                 "zmienna `bufor` w wołającym nadal wskazuje to, co wcześniej (NULL). Żeby "
                 "zmienić wartość WSKAŹNIKA wołającego, trzeba pisać POD ADRES, który przyszedł: "
                 "`*p = malloc(10)` — operator GWIAZDKI (dereferencja) sięga do zmiennej "
                 "wskazywanej przez `&bufor` i tam zapisuje nowy wskaźnik. Wersja działająca "
                 "poprawnie wymaga, by wołający przekazał `&bufor` (ADRES WSKAŹNIKA) — stąd dwa "
                 "POZIOMY pośrednictwa. Przypadek, w którym nawet `*p = malloc(10)` zawodzi: "
                 "gdy wołający przekaże wskaźnik do zmiennej, która już nie istnieje (np. adres "
                 "zmiennej lokalnej innej funkcji po jej powrocie) — to ta sama pułapka co "
                 "zwracanie adresu zmiennej lokalnej. Drugi przypadek: gdy `p` samo jest NULL "
                 "(nie sprawdzono), dereferencja `*p` to natychmiastowe naruszenie pamięci. "
                 "Trzeci, praktyczny: gdy użyje się `char *p` i alokacji wewnątrz, wołający nie "
                 "ma jak odebrać wskaźnika — stąd konwencja, że funkcja ZWRACA wskaźnik "
                 "(`char *alokuj(void)`), zamiast modyfikować parametr. Reguła: w C nie ma "
                 "przekazywania przez referencję — jest tylko wartość, więc każda zmiana "
                 "wymaga wskaźnika o poziom wyżej."
             ),
             expect="Parametr to kopia wskaźnika; zmieniać trzeba przez *p (dereferencja). "
                    "Zawodzi przy nieistniejącej zmiennej, NULL i braku drugiego poziomu.")
]


def fill() -> None:
    register(_T)
