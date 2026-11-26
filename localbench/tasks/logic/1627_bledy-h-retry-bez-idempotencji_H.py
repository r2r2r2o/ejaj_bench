"""bledy-h-retry-bez-idempotencji — Błędy: ponawianie bez idempotencji dubluje płatności (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="bledy-h-retry-bez-idempotencji", domain="bledy",
             difficulty=3, tags=["edge"],
             title="Błędy: ponawianie bez idempotencji dubluje płatności (H)",
             prompt=(
                 "Płatność przechodzi: serwer banku księguje obciążenie, ale odpowiedź ginie po "
                 "timeoucie. Aplikacja ponawia żądanie trzy razy i klient widzi cztery "
                 "obciążenia. Logi nie zawierają żadnego błędu — wszystkie żądania zwróciły 200. "
                 "Wyjaśnij, dlaczego ponowienie jest tu groźne, i co trzeba było zrobić inaczej."
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["idempoten", "idempotentn", "idempotencji"],
                 ["klucz", "kluczem", "token"],
                 ["timeout", "nie wie", "niepewn", "nie wiadomo", "stracił odpowiedź", "stracil odpowiedź",
                  "brak odpowiedzi"],
                 ["powtórz", "powtorz", "ponow", "retry", "retry"],
                 ["deduplikacj", "dedup", "zduplikowan", "dwa razy", "wykona się raz", "wykona sie raz"],
             ]),
             solution=(
                 "Ponawianie jest groźne, bo TIMEOUT nie mówi, czy operacja się wykonała — mówi "
                 "tylko, że nie dotarła odpowiedź. Serwer NIE WIE, co się stało po drugiej "
                 "stronie, a klient zakłada najgorsze i wysyła żądanie ponownie. Bez mechanizmu "
                 "rozpoznawania duplikatów każde ponowienie wykonuje operację od nowa: cztery "
                 "obciążenia i zero błędów w logach, bo HTTP 200 to poprawna odpowiedź na "
                 "każde z czterech żądań. Rozwiązaniem jest IDEMPOTENCJA: klient nadaje żądaniu "
                 "unikalny KLUCZ (idempotency key, zwykle UUID generowany raz, przed pierwszym "
                 "wysiłkiem) i wysyła ten sam klucz przy każdym PONOWIENIU. Serwer zapisuje "
                 "klucz razem z wynikiem operacji i przy duplikacie zwraca ZAPISANY wynik "
                 "zamiast wykonywać przelew — DEDUPLIKACJA po kluczu. Dopiero wtedy retry jest "
                 "bezpieczne. Uzupełniająco: ponawiać należy tylko operacje idempotentne z "
                 "natury (GET, PUT ze stanem docelowym) lub te z kluczem, z rosnącym opóźnieniem "
                 "i limitem prób; logować każde ponowienie z tym samym identyfikatorem "
                 "korelacji, żeby dało się policzyć duplikaty. „Wszystkie żądania zwróciły 200” "
                 "to nie dowód poprawności — to dowód, że nikt nie sprawdził skutków."
             ),
             expect="Timeout nie przesądza, czy operacja się wykonała; potrzebny klucz "
                    "idempotencji i deduplikacja po nim.")
]


def fill() -> None:
    register(_T)
