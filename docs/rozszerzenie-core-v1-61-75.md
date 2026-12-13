# Rozszerzenie `core-v1`: karty 61–75

Kontynuacja [kart 51–60](rozszerzenie-core-v1-51-60.md). **Postęp: 0/15 kart sprawdzonych; 0 przyjęć do rdzenia.**

Źródło: `results/bench-20261211-155835.json` i `results/runspec-9e0a390d7cb4.json`. Pula jest ta sama co poprzednio: 1013 odpowiedzi z pełnym zapisem, zakończeniem `stop`, liczbą tokenów w granicach limitu wysłanego w żądaniu i efektywnym poleceniem zgodnym z rejestrem. Wyłączono 61 kluczy z listy pilotażowej, 60 z dwóch poprzednich partii oraz `instr-u-wieloetapowe` jako wcześniej odnotowany bliski duplikat. Pozostało 891 kluczy.

Z każdej grupy wybrano trzy klucze: po jednym z trzech dziedzin o największych kwotach w pierwszej partii, a przy remisie według kolejności z tamtej listy. W wykonaniu wybrano dwa zadania `code` i jedno `sql`, zgodnie z proporcją 7:3 z pierwszej partii i z tych samych dziedzin. Grupy bez wykonania obejmują tylko zadania tekstowe, tak jak w poprzednich partiach. W każdej kwocie wybrano pierwszy pozostały klucz według rosnącego SHA-256 tekstu `core-extension-v1:<klucz>`. Ta sama procedura odtwarza dokładnie obie poprzednie kolejki. Przy doborze nie odczytywano odpowiedzi ani ocen.

Pominięto `csv-v-bom-na-poczatku`, bliski duplikat karty 44 `csv-h-bom-utf8`: obie dotyczą BOM ukrywającego nagłówek pierwszej kolumny. Był to ostatni kwalifikujący się klucz CSV, więc trzecie miejsce w strukturach przeszło na następną dziedzinę według kwot i kolejności listy, czyli XML.

- Liczby: matematyka, prawdopodobieństwo, statystyka.
- Logika: logika, wnioskowanie, rozumowanie.
- Język: angielski, polski, instrukcje.
- Struktury: JSON, YAML, XML (zamiast CSV).
- Wykonanie: 2 × `code` (kod, algorytmy, algorytmika, debugowanie, struktury danych), 1 × `sql` (dane, SQLite).

Każda karta przechodzi ten sam test autora co poprzednie partie: wzorzec, co najmniej dwa poprawne warianty, co najmniej cztery negatywy i próby punktów częściowych tam, gdzie kryteria są niezależne. Tam, gdzie poprawność jest niepodzielna, skala pozostaje 0/1. Rodzaj weryfikatora i kontrakt v3 zadania nie powinny się zmieniać; zmiana wymaga osobnego uzasadnienia. Odtworzenie odpowiedzi modelu jest diagnostyczne. Formalne dopuszczenie wymaga [niezależnej recenzji](walidacja-rdzenia.md#plan-dopuszczenia).

| # | Grupa | Zadanie | Poziom | Stan |
|---:|---|---|---:|---|
| 61 | Liczby | `mat-procent-punkty` | 3 | kolejka |
| 62 | Logika | `log-sudoku` | 3 | kolejka |
| 63 | Język | `en-u-cohesion-devices` | 6 | kolejka |
| 64 | Struktury | `json-v-merge-patch-tablica` | 5 | kolejka |
| 65 | Wykonanie | `debug-regex` | 3 | kolejka |
| 66 | Liczby | `prob-bez-zwracania` | 2 | kolejka |
| 67 | Logika | `wniosk-v-z-falszu-wynika-wszystko` | 5 | kolejka |
| 68 | Język | `pl-h-biernik-żywotność` | 4 | kolejka |
| 69 | Struktury | `yaml-h-wciecie-tabulatorem` | 4 | kolejka |
| 70 | Wykonanie | `u-top-python-suma-cyfr` | 6 | kolejka |
| 71 | Liczby | `stat-u-wielokrotne-testowanie` | 6 | kolejka |
| 72 | Logika | `rozum-u-trzej-swiadkowie` | 6 | kolejka |
| 73 | Język | `instr-v-trzy-powody-bez-cyfr` | 5 | kolejka |
| 74 | Struktury | `xml-h-namespaces` | 4 | kolejka |
| 75 | Wykonanie | `sqlite-v-wersja-bazy` | 5 | kolejka |

## Karty i dowody

Wpisy dodajemy po sprawdzeniu każdej karty, w formacie poprzednich partii: kontrakt, błąd dotychczasowej oceny, zmiana i dowód oraz diagnostyczny wynik Qwen przed zmianą i po niej. Próby trafiają do `tests/test_core_extension_61_75.py`.
