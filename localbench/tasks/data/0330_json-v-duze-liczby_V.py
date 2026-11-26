"""json-v-duze-liczby — JSON: duża liczba całkowita traci precyzję (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key='json-v-duze-liczby', domain='json',
             difficulty=4,
             tags=[],
             title='JSON: duża liczba całkowita traci precyzję (V)',
             prompt='Identyfikator 64-bitowy zapisany w JSON po stronie przeglądarki zmienia ostatnią cyfrę. Czy to błąd serializacji i co zrobić?',
             max_tokens=950,
             # F0484: powyżej 2^53 znika CIĄGŁOŚĆ dokładnych, nie dokładność
             # wszystkich — większe parzyste (2^53+2, 2^54) nadal są dokładne.
             evaluator=reject_specific_claim(must_have([
                 ['precyzj', 'dokładnoś', 'dokladnos', 'zaokrągl', 'zaokragl'],
                 ['double', 'float', '64 bit', 'zmiennoprzecink', 'ieee'],
                 ['ciąg', 'string', 'tekst', 'cudzysłow', 'cudzyslow'],
                 ['nie jest błęd', 'nie jest bled', 'specyfikacj', 'poprawne zachowanie', 'oczekiwan'],
                 ['ciągł', 'ciag', 'nie wszystkie', 'niektóre', 'niektore', 'parzyst',
                  'pojedyncz', 'indywidualnie'],
             ]), ["wszystkie.*powyzej 2", "wszystkie.*powyżej 2", "kazda.*powyzej 2",
                   "kazdy.*powyzej 2", "wszystko wieksze traci", "wszystko większe traci"]),
             solution='To NIE JEST BŁĄD serializacji: specyfikacja JSON nie rozróżnia typów liczb, a JavaScript reprezentuje je jako DOUBLE w standardzie IEEE 754. Powyżej 2^53 znika CIĄGŁOŚĆ dokładnych liczb całkowitych — ale NIE WSZYSTKIE większe tracą dokładność: 9007199254740993 (nieparzysta tuż za granicą) zaokrągla się do 9007199254740992, natomiast większe PARZYSTE (2^53+2, 2^54, potęgi dwójki) są reprezentowane DOKŁADNIE. Identyfikator 64-bitowy przekracza bezpieczny ciągły zakres ±(2^53−1), więc ostatnie cyfry się ZAOKRĄGLAJĄ. Rozwiązanie: przenosić takie wartości jako CIĄG ZNAKÓW (string w cudzysłowach) i konwertować na typ całkowity dopiero w warstwie, która go naprawdę obsługuje (BigInt, long, decimal). Ten sam problem dotyczy kwot pieniężnych i numerów kart. Zasada: w JSON liczby są bezpieczne w sposób ciągły tylko do 2^53, identyfikatory — jako tekst.',
             expect='To NIE JEST BŁĄD serializacji: specyfikacja JSON nie rozróżnia typów liczb, a JavaScript reprezentuje je jako DOUBLE w standardzie IEEE 754, gdzie wszystkie całkowite powyżej 2^53 tracone są bez reszty — ostatnie cyfry się ZAOKRĄGLAJĄ.')
]


def fill() -> None:
    register(_T)
