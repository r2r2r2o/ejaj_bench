"""webforms-viewstate — WebForms: ViewState — do czego i kiedy wyłączyć

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="webforms-viewstate", domain="webforms", kind="text", difficulty=2,
             tags=["statyczna"],
             title="WebForms: ViewState — do czego i kiedy wyłączyć",
             prompt=("Czym jest ViewState w WebForms, jak jest przenoszony między żądaniami "
                     "i kiedy warto go wyłączyć? Wspomnij o bezpieczeństwie."),
             max_tokens=900,
             evaluator=must_have([
                 [["hidden", "ukryt", "__viewstate", "pole"]],
                 [["base64", "zakodowan", "serializowan"]],
                 [["szyfrowan", "machash", "signed", "podpis", "widoczn"]],
                 [["duz", "rozmiar", "payload", "waga", "zmniejsz", "wylacz"]],
             ]),
             expect="ViewState to zakodowany w base64 stan kontrolek w ukrytym polu `__ViewState` "
                    "wysyłanym do klienta. Można go podpisać (MAC) i zaszyfrować; wyłącza się go dla "
                    "dużych gridów (rozmiar strony) i wszędzie tam, gdzie dane nie mogą wyciec do klienta.",
             solution="ViewState to serializowany stan kontrolek w ukrytym polu __ViewState, "
                      "kodowany base64 i podpisywany (MAC), opcjonalnie szyfrowany. Wyłączać przy dużych "
                      "gridach (rozmiar, payload) i danych wrażliwych — base64 to nie szyfrowanie.")
]


def fill() -> None:
    register(_T)
