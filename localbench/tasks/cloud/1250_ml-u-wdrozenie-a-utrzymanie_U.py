"""ml-u-wdrozenie-a-utrzymanie — ML: prototyp w notesie, a produkt w systemie

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ml-u-wdrozenie-a-utrzymanie", domain="ml", difficulty=5,
             tags=["statyczna"],
             title="ML: prototyp w notesie, a produkt w systemie",
             prompt=(
                 "Model powstał w notesie analitycznym i trzeba go wdrożyć jako usługę. Opisz, "
                 "co trzeba odtworzyć i zabezpieczyć, żeby wyniki w produkcji zgadzały się z "
                 "badaniem, i gdzie najczęściej się to psuje."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["przetwarzanie", "przygotowan", "transformacj", "potok", "pipeline", "te same kroki", "odtworzen"],
                 ["wersj", "wersjonowan", "zależnośc", "zaleznos", "bibliotek", "środowisk", "srodowisk", "odtwarzaln"],
                 ["cechy", "obliczan", "trening", "uczenie", "serwowan", "niespójn", "niespojn", "rozjazd"],
                 ["opóźnien", "opoznien", "czas odpowiedzi", "przepustowoś", "przepustowosc", "zasob", "wydajnośc", "wydajnosc"],
                 ["test", "porównan", "porownan", "zgodnośc", "zgodnosc", "monitor", "regresj", "walidacj"],
             ]),
             solution=(
                 "Trzeba odtworzyć wszystko, co wpłynęło na wynik: PRZETWARZANIE danych w tej "
                 "samej kolejności (uzupełnianie braków, kodowanie kategorii, skalowanie), "
                 "WERSJE bibliotek i ŚRODOWISKA, oraz kolejność i dobór CECH. Najczęstsza "
                 "awaria to ROZJAZD między obliczaniem cech przy UCZENIU i przy SERWOWANIU — w "
                 "produkcji liczy się je innym kodem albo w innym momencie, więc model dostaje "
                 "inne dane niż te, na których się uczył (problem „train-serving skew”). Środki: "
                 "jeden wspólny POTOK cech używany w obu ścieżkach, ZAPISYWANIE surowych wejść i "
                 "wyników do odtworzenia predykcji, WERSJONOWANIE modelu i potoku razem. Drugi "
                 "obszar: wymagania OPERACYJNE — czas ODPOWIEDZI, PRZEPUSTOWOŚĆ, ZASOBY i koszt "
                 "jednostkowy, obsługa braków i nietypowych wejść. Trzeci: TESTY ZGODNOŚCI, "
                 "które porównują wynik nowej implementacji z wzorcem na ustalonym zbiorze i "
                 "łapią REGRESJĘ przed wdrożeniem."
             ),
             expect="Odtworzenie potoku, wersji i cech; rozjazd trening–serwowanie; testy zgodności i wymagania operacyjne.")
]


def fill() -> None:
    register(_T)
