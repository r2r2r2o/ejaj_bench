"""winforms-h-errorprovider — WinForms: wskazywanie błędnych pól

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _error_provider(text: str, reference: str = '') -> tuple[float, str]:
    import re

    body = (text or '').casefold()
    provider = bool(re.search(r'\berror\s*provider\b', body))
    binding = 'idataerrorinfo' in body and bool(re.search(r'\b(?:datasource|bindtodataanderrors)\b', body))
    update = binding or bool(re.search(r'\bseterror\b', body))
    displays = bool(re.search(r'\b(?:ikon\w*|tooltip\w*|podpowied\w*)\b', body))
    clear = bool(re.search(r'\bseterror\s*\([^,\n]+,\s*(?:""|string\.empty)\s*\)', body)
                 or re.search(r'\b(?:pust\w*\s+(?:napis|komunikat|tekst|łańcuch)|string\.empty)\b', body)
                 or re.search(r'\b(?:errorprovider\w*|provider\w*)\.clear\s*\(', body)
                 and re.search(r'\b(?:ponown\w*|przywr\w*)[^.;\n]{0,55}\bpozostał\w*', body))
    score = 0.25 * sum((provider, update, displays, clear))
    return (score if provider and update else min(score, 0.5)), (
        f'komponent={provider} | ustawienie={update} | wskazanie={displays} | czyszczenie={clear}'
    )

_T: list[Task] = [
    Task(key="winforms-h-errorprovider", domain="winforms", difficulty=3, tags=["edge", "statyczna"],
             title="WinForms: wskazywanie błędnych pól",
             prompt=(
                 "W formularzu WinForms chcesz wskazywać błędy przy poszczególnych polach, bez "
                 "otwierania okien dialogowych. Wskaż wbudowany komponent do tego celu i opisz, "
                 "jak przypisać komunikat do pola, jak zobaczy go użytkownik oraz jak taki komunikat usunąć."
             ),
             max_tokens=550,
             evaluator=_error_provider,
             solution=(
                 "Służy do tego komponent `ErrorProvider` umieszczony na formularzu. Dla każdej "
                 "kontrolki wywołujesz `SetError(kontrolka, komunikat)`, a pusty napis błąd czyści — "
                 "komunikat pojawia się w podpowiedzi przy IKONIE obok kontrolki. Walidację robi się "
                 "np. w zdarzeniu `Validating` albo przy obsłudze przycisku Zapisz. Dzięki temu użytkownik widzi "
                 "wszystkie błędy naraz, bez modalnych okien."
             ),
             expect="ErrorProvider.SetError(kontrolka, komunikat) pokazuje ikonę z podpowiedzią; pusty komunikat usuwa wskazanie.")
]


def fill() -> None:
    register(_T)
