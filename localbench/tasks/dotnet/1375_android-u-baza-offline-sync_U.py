"""android-u-baza-offline-sync — Android: synchronizacja offline bez konfliktów

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="android-u-baza-offline-sync", domain="android", difficulty=5,
             tags=["statyczna"],
             title="Android: synchronizacja offline bez konfliktów",
             prompt=(
                 "Aplikacja działa offline i synchronizuje dane po powrocie sieci. Opisz, jak "
                 "uniknąć nadpisania cudzych zmian, jak rozpoznać duplikaty i jak rozwiązać konflikt. "
                 "Podaj nazwy technik."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["wersj", "version", "rewizj", "revision", "etag", "updated_at"],
                 ["idempot", "idempotentn", "klucz idempotentn", "client id", "uuid"],
                 ["konflikt", "conflict", "kolizj"],
                 ["last write", "ostatni zapis", "wektor", "vector clock", "scalanie", "scal", "merge", "ręczn", "reczn", "użytkownik", "uzytkownik"],
             ]),
             solution=(
                 "Trzy filary. (1) WERSJONOWANIE: każdy rekord ma WERSJĘ/ETAG; zapis z nieaktualną "
                 "wersją jest odrzucany, więc nie nadpisujemy cudzych zmian po cichu. (2) "
                 "IDEMPOTENCJA: operacje mają KLUCZ IDEMPOTENTNY (UUID nadany na kliencie), więc "
                 "ponowna wysyłka po zerwaniu sieci nie tworzy DUPLIKATÓW. (3) ROZWIĄZANIE "
                 "KONFLIKTÓW: jawna strategia — LAST WRITE WINS wg znacznika czasu, WEKTORY "
                 "ZEGAROWE do wykrycia równoległych zmian albo scalanie po polach. Zmiany czekają "
                 "lokalnie w KOLEJCE/OUTBOX i są wypychane w kolejności."
             ),
             expect="Wersje/ETag, klucze idempotentne, jawne rozwiązywanie konfliktów, outbox.")
]


def fill() -> None:
    register(_T)
