"""wcf-u-diagnostyka-rozproszona — WCF: zgłoszenia o wolnych odpowiedziach bez wspólnego obrazu

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wcf-u-diagnostyka-rozproszona", domain="wcf", difficulty=5,
             tags=["statyczna"],
             title="WCF: zgłoszenia o wolnych odpowiedziach bez wspólnego obrazu",
             prompt=(
                 "Użytkownicy zgłaszają wolne odpowiedzi, ale logi aplikacji i usług nie układają "
                 "się w jeden obraz, bo każdy zapisuje po swojemu. Opisz, co wprowadzić, żeby "
                 "dało się odpowiedzieć na pytanie „gdzie to zwalnia”."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["korelacj", "identyfikator", "trace", "znacznik", "numer żądania"],
                 ["śledzen", "sledzen", "ślad", "slad", "rozproszon", "rozproszon", "wywołan", "wywolan"],
                 ["czas", "czasu", "opóźnien", "opoznien", "zmierzon", "pomiar", "durat"],
                 ["standard", "wspóln", "wspoln", "format", "jednolity", "uzgodnion", "konwencj"],
                 ["próbkowan", "probkowan", "narzut", "koszt", "wydajnośc", "wydajnosc", "objętośc", "objetosc"],
             ]),
             solution=(
                 "Wprowadzić ŚLEDZENIE ROZPROSZONE: każdemu żądaniu nadać IDENTYFIKATOR "
                 "KORELACJI, przekazywany w każdym WYWOŁANIU, i zapisywać ZNACZNIK CZASU oraz "
                 "CZAS trwania (DURACJĘ) każdego etapu. Wszystkie warstwy muszą pisać w JEDNYM, "
                 "UZGODNIONYM FORMALNIE FORMACIE do wspólnego miejsca — inaczej każdy zespół ma "
                 "własne logi i nikt nie układa obrazu. To daje ŚLAD pokazujący, gdzie powstało "
                 "OPÓŹNIENIE. Uwagi praktyczne: PRÓBKOWANIE przy dużym ruchu, bo pełne ślady "
                 "generują ogromny NARZUT objętości i kosztu; synchronizacja zegarów; rozróżnienie "
                 "czasu oczekiwania (sieć, kolejka) od czasu przetwarzania. Warunek konieczny: "
                 "identyfikator musi przechodzić przez WSZYSTKIE wywołania, także asynchroniczne i "
                 "przez granice usług — inaczej ślad się urywa i pytanie „gdzie to zwalnia” "
                 "znów pozostaje bez odpowiedzi."
             ),
             expect="Identyfikator korelacji, śledzenie rozproszone z czasem trwania, wspólny format i miejsce, próbkowanie i zegary.")
]


def fill() -> None:
    register(_T)
