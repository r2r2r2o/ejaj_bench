# Interpretacja wybranych audytów jakości v3

Te narzędzia są opcjonalne, odczytują **jawnie podany plik**, nie zmieniają
scoringu ani rankingu. Każde bada inny wycinek. Nawet łącznie nie poświadczają
pochodzenia, kompletności planu, prawdziwości wyników czy jakości odpowiedzi.
Różne statusy z jednego pliku nie muszą oznaczać sprzeczności.

Uwaga: powłoka otwiera `> plik` przed startem narzędzia. Jeśli wyjście
przekierujesz na wejście lub jego symlink/hardlink, powłoka może obciąć dane,
chociaż kod audytu ich nie zapisuje. Używaj oddzielnych, niealiasujących
plików; jednorazowa kontrola nie chroni przed wyścigiem/podmianą ścieżek.

| Polecenie | Co obejmuje | Czego nie dowodzi |
|---|---|---|
| `python tools/audyt_score_wynikow.py wynik.json` | Klasy wartości score w rekordach, błędy, duplikaty i wybrane sygnały pominięć. | Semantyczna poprawność oceny, spójność sum i grup, kompletność względem planu. |
| `python tools/audyt_podsumowania_jakosci.py wynik.json` | Spójność globalnych `score`, `max`, `pct` z aktywnymi rekordami; `coverage_pct` tylko typ i zakres. | Klucze/duplikaty, faktyczne pokrycie planu, wartości w grupach. |
| `python tools/audyt_licznikow_pokrycia.py wynik.json` | Arytmetyka trzech zadeklarowanych pól i potencjalna różnica progu 90% po zaokrągleniu; jeśli plik deklaruje też `coverage_state`, jego zgodność z własnym procentem i mianownikiem. | Rzeczywiste rekordy, plan, poprawność licznika, pochodzenie i wybór zwycięzcy. |
| `python tools/audyt_grup_jakosci.py wynik.json` | Obecność grup `by_domain`/`by_level` oraz ich `score`, `max`, `pct`, `count` względem aktywnych rekordów. | Klucze/duplikaty, globalne sumy, grupy kompetencji, poprawność ocen. |
| `python tools/audyt_samooceny_poziomow.py wynik.json` | Siedem wybranych pól samooceny per poziom względem aktualnego scorera. | Poprawność samooceny, niezależny cross-grade, kalibracja, score jakości. |

Suma i grupy używają tych samych funkcji wag co obecny scorer. Wymagają
ścisłych typów score/level oraz bool `error` lub jego braku; grupy dodatkowo
wymagają niepustej domeny. Rekord z `error=true` jest pomijany: **mieszanka
aktywnych i błędnych rekordów może mimo to mieć status ograniczony**. Pusty
zbiór lub same błędy oznaczają niepełność; jeśli jest jednocześnie wykryty
sygnał, ma pierwszeństwo, a flaga niepełności pozostaje prawdziwa. `by_domain`
to domeny w rekordach, a nie grupy kompetencyjne. Audyt samooceny korzysta z
obecnej logiki scorera, m.in. z jego interpretacji pola `error`.

Przykłady fikcyjnych dokumentów z osobnej próby (nie są wynikami modeli):

| Sytuacja | Score | Suma | Grupy | Samoocena per poziom |
|---|---|---|---|---|
| Spójne agregaty | brak ostrzeżeń | ograniczony | ograniczony | ograniczony |
| Zmieniony tylko globalny `pct` | brak ostrzeżeń | sygnały | ograniczony | ograniczony |
| Zmieniony tylko `by_domain[].pct` | brak ostrzeżeń | ograniczony | sygnały | ograniczony |
| Powtórzony klucz, sumy wyliczone z obu rekordów | ostrzeżenia | ograniczony | ograniczony | ograniczony |
| Historyczny score `"0.5"` | brak ostrzeżeń | niepełne | niepełne | ograniczony |
| Brak rekordów | niepełne | niepełne | niepełne | niepełne |
| Wszystkie rekordy mają `error=true` | ostrzeżenia | niepełne | niepełne | niepełne |

To przykłady dla konkretnych danych, nie uniwersalna tabela wszystkich wejść.
W każdym z powyższych audytów CLI exit **0** oznacza wyłącznie brak sygnału
w swoim ograniczonym zakresie, **1** sygnały/ostrzeżenia, **2** niepełność bez
sygnałów lub błąd wejścia. Sprawdź również flagę `niepelne_dane` i liczniki,
bo sygnały mogą wystąpić łącznie z niepełnością. Sposób klasyfikacji typów,
błędów i niepełności różni się między audytami; nie zamieniaj tych kodów na
jedną decyzję o publikacji lub zwycięzcy.

CLI `audyt_score_wynikow.py` toleruje niestandardowe stałe NaN/Infinity i
zgłasza je jako ostrzeżenie; pozostałe odrzucają je jako niepoprawny JSON.
Audyt liczników nie patrzy w rekordy ani plan i nie wchodzi do powyższej macierzy
fikcyjnych przykładów. Dla 1808/2009=89,995…% i deklaracji 90,00% może
zgłosić różnicę progów, mimo zgodności z zaokrągleniem. To różnica warunkowa
na deklaracjach, nie dowód o faktycznym wykonaniu lub zwycięzcy.
Jeżeli plik deklaruje `coverage_state`, audyt dokłada licznik `niezgodny_stan`:
sygnał pojawia się, gdy stan przeczy własnemu procentowi albo mianownikowi
(`pelne` przy 40%, `pelne` bez nazwanego `coverage_basis`). Dokument starszy niż
to pole nie dostaje sygnału za jego brak. Definicja progu i stanów jest jedna,
w `localbench/pokrycie.py` — audyt nie ma własnej kopii liczby.
Wszystkie powyższe ograniczają plik do 20 MiB; dalsze limity zależą od
audytu. CLI mogą różnie formatować błędy argumentów. Nie podawaj sekretów
jako argumentów: nazwy i ścieżki mogą trafić do historii powłoki, listy
procesów albo stderr. Liczniki także mogą być wrażliwe. Oryginał pliku nie
jest redagowany, a żaden audyt nie jest sandboxem ani kontrolą dostępu.
