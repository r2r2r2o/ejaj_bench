"""ds-u-persystencja-struktur — Struktury: zapis stanu struktury i odtwarzanie po restarcie

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ds-u-persystencja-struktur", domain="struktury_danych", difficulty=5,
             title="Struktury: zapis stanu struktury i odtwarzanie po restarcie",
             prompt=(
                 "Aplikacja trzyma w pamięci dużą strukturę i musi ją odtworzyć po restarcie bez "
                 "długiego przestoju. Opisz, jak zapisywać i odtwarzać stan oraz na co uważać przy "
                 "zmianach formatu."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["serializacj", "zapis", "format", "kodowan", "kodowanie"],
                 ["wersj", "numer", "zgodnośc", "zgodnosc", "migracj"],
                 ["migawk", "snapshot", "punkt", "okresow", "przyrost", "przyrostow", "delta"],
                 ["odtworzen", "odtworzy", "wczytan", "ładowan", "ladowan", "start"],
                 ["integralnośc", "integralnos", "suma kontroln", "sprawdzen", "weryfikacj"],
             ]),
             solution=(
                 "ZAPIS stanu: SERIALIZACJA do stabilnego FORMATU (binarnego lub tekstowego) z "
                 "numerem WERSJI na początku; przy dużych strukturach nie zapisuje się całości za "
                 "każdym razem, lecz MIGAWKĘ (SNAPSHOT) co jakiś czas plus PRZYROST/DELTĘ zmian "
                 "między nimi. ODTWORZENIE: wczytanie migawki i dogranie delty, z WERYFIKACJĄ "
                 "INTEGRALNOŚCI (SUMA KONTROLNA) po każdym etapie. ZMIANY FORMATU: nowe pola "
                 "tylko z wartością domyślną, MIGRACJA ze starej WERSJI przy wczytaniu, testy "
                 "zgodności na plikach z poprzednich wydań. Uwagi praktyczne: zapisywać do pliku "
                 "tymczasowego i podmieniać atomowo (żeby restart w trakcie nie zostawił "
                 "połowy), rozważyć zapis z okresowym wymuszaniem na nośnik oraz LIMIT czasu "
                 "STARTU — jeśli odtwarzanie trwa zbyt długo, migawki są za rzadkie."
             ),
             expect="Serializacja z wersją, migawka plus delta, weryfikacja sumy kontrolnej, migracje przy wczytaniu, zapis atomowy.")
]


def fill() -> None:
    register(_T)
