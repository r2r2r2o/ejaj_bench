"""webforms-v-kontrolki-dynamiczne — WebForms: kontrolki dodane w kodzie znikają po kliknięciu

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="webforms-v-kontrolki-dynamiczne", domain="webforms", difficulty=4,
             tags=["statyczna"],
             title="WebForms: kontrolki dodane w kodzie znikają po kliknięciu",
             prompt=(
                 "Kontrolki dodawane w kodzie są widoczne po pierwszym otwarciu strony, ale po "
                 "kliknięciu przycisku znikają, a wpisane w nich wartości giną. Wyjaśnij, dlaczego "
                 "strona ich nie pamięta, i jak to poprawić."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["odtworz", "odtworzen", "ponown", "każd", "kazd", "żądani", "zadani"],
                 ["stan", "widok", "viewstate", "utrat", "ginie", "przepad"],
                 ["faz", "etap", "init", "wczesn", "przed", "ładowan", "ladowan"],
                 ["identyfikator", "nazw", "spójn", "spojn", "ten sam", "kolejnośc", "kolejnosc"],
             ]),
             solution=(
                 "Kontrolki tworzone w kodzie nie są częścią strony z pliku, więc strona ich nie "
                 "ODTWARZA automatycznie — a skoro ich nie ma w momencie odczytu STANU i "
                 "odtworzenia, ich wartości giną. Trzeba tworzyć je PONOWNIE przy KAŻDYM ŻĄDANIU, "
                 "w odpowiednio WCZESNEJ FAZIE/ETAPIE (przed ładowaniem stanu i obsługą ZDARZEŃ), "
                 "na podstawie danych trwałych (np. liczby wierszy z bazy). Warunki: ta sama "
                 "KOLEJNOŚĆ i te same identyfikatory/NAZWY przy każdym tworzeniu, inaczej "
                 "mechanizm nie dopasuje kontrolek do zapamiętanego stanu. Wniosek: struktura "
                 "dynamiczna musi być odtwarzalna z danych, a nie tylko z pierwotnego zdarzenia; "
                 "gdy tak jest, wartości i zdarzenia przetrwają kliknięcia."
             ),
             expect="Kontrolki trzeba odtwarzać przy każdym żądaniu w wczesnej fazie, w tej samej kolejności i z tymi samymi identyfikatorami.")
]


def fill() -> None:
    register(_T)
