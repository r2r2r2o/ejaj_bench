"""pl-v-bledy-fleksyjne — Polski: błędne formy fleksyjne (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="pl-v-bledy-fleksyjne", domain="polski", difficulty=4, tags=["statyczna"],
             title="Polski: błędne formy fleksyjne (very hard)",
             prompt=(
                 'Wskaż błędy w: „wziąść”, „włanczać”, „w każdym bądz razie”, „tą książkę”. Wyjaśnij każdy i podaj regułę.'
             ),
             max_tokens=600,
             evaluator=must_have([
                 ['wziąć', 'wziasc'],
                 ['włączać', 'wlaczac'],
                 ['bądź', 'w każdym razie'],
                 ['tę książkę', 'tę ksiażkę', 'biernik'],
                 ['nie istnieją', 'nie istnieje', 'nie ma takiej', 'błędn'],
             ]),
             solution=(
                 "„Wziąść” to błąd — poprawna forma to WZIĄĆ (bez ś). „Włanczać” to błąd — "
                 "poprawnie WŁĄCZAĆ (od „włączyć”). „W każdym BĄDŹ razie” pisze się przez „bądź” "
                 "(od „bądź”), a nie „bądz”. „TĄ książkę” też jest błędem w bierniku: poprawnie "
                 "TĘ książkę — „tą” jest formą narzędnika. Wspólny mianownik: to formy, które "
                 "NIE ISTNIEJĄ w odmianie, a upowszechniły się ze słuchu."
             ),
             expect="wziąć, włączać, bądź razie, tę książkę — formy nieistniejące, utrwalone ze słuchu.")
]


def fill() -> None:
    register(_T)
