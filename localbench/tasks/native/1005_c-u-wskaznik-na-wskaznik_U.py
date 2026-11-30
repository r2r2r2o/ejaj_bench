# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=c-u-wskaznik-na-wskaznik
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
"""c-u-wskaznik-na-wskaznik — C: funkcja nie zmienia wskaźnika wołającego (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="c-u-wskaznik-na-wskaznik", domain="c",
             level=6,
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
             expect="""Parametr to kopia wskaźnika; zmieniać trzeba przez *p (dereferencja). Zawodzi przy nieistniejącej zmiennej, NULL i braku drugiego poziomu.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: adres, wartość wskaźnika, wartosc wskaznika, zmienna lokalna, adres wskaźnika, wskaźnik do wskaźnika, wskaznik do wskaznika, &bufor.""")
]


def fill() -> None:
    register(_T)
