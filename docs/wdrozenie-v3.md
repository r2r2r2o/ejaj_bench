# Stan wdrożenia v3 i wyniki WSL

## Stan kodu

- Migracja obejmuje 1786 zadań. Aktualny zestaw: `ts-1cb9261eea01`.
  `manifest/task-spec-v3.json` opisuje kontrakt; `manifest/tasks-manifest.json`
  ustala tożsamość wersji treści i rubryk. Migracja zmieniła też treść części
  zadań i rubryk, więc starych pomiarów nie należy porównywać bezpośrednio.
- `tools/v3_migracja.py --check` i `tools/v3_audyt.py` działają bez danych sesji.
  Opcjonalne `py tools/v3_audyt.py --difficulty` sprawdza [oceny trudności](../JSONdata/audit_data/ocena_trudnosci.json)
  dla `ts-1cb9261eea01`, bez kolejki i bez wpływu na scoring. Audyt porównuje
  etykietę z manifestem zestawu i pokrycie kluczy z rejestrem; nie kalibruje
  ani nie potwierdza empirycznie tych ocen.
- Migawka źródłowa WSL obejmuje kod i jawne zależności v3, ale nie katalogi
  sesji ani wyniki. Jest to mechanizm pakowania źródeł, nie dowód działania
  izolacji WSL.
- `resume` odrzuca wadliwy format `error`/`score` bez zapisu. Brak oceny nie jest
  zerem; zero zapisane liczbowo jest oceną. Podsumowanie nie zgaduje protokołu
  na podstawie bieżącego środowiska.
- Raport rozdziela `statistical_gate_passed` od `publishable`. Wyniki v3 są
  opisowe i nie dopuszczają rankingu. Grupa z `capability_group` ma pierwszeństwo
  przed rejestrem. Dwie sprzeczne deklaracje wykluczają parę z porównania grup,
  ale nie z ogółu. Nieznana deklaracja nie uruchamia fallbacku do rejestru.

## Weryfikacja

- Windows, Python 3.13: oba manifesty zgodne; standardowy audyt 5/5,
  a opcjonalny audyt trudności 6/6. Zainstalowany poza repo wheel załadował 1786 zadań, TaskSpec v3
  i RunSpec w schemacie 2; `resume` dał ten sam wynik co kod źródłowy.
- Szeroka regresja na migawce kodu, Windows, `pytest -n 12 --dist loadfile` (`pytest-xdist`):
  **1791 zaliczonych, 22 pominięte, 0 błędów** w 635,49 s (169 plików).
  Selekcja obejmowała m.in. v3, `resume`, `merge` i launcher WSL, bez markerów
  `toolchain` i `slow`, bez danych sesji, przy `LOCALBENCH_UNSAFE_EXEC=0`.
  Pominięcia dotyczyły uprawnień do symlinków, funkcji POSIX, opcjonalnego
  `psycopg` lub jawnie niedostarczonych danych historycznych.
- Pełna bramka z toolchainami i kontrolowany pilotaż A/B nie zostały uruchomione
  w ramach tej weryfikacji. Instrukcje: [CI](CI.md) i [README](../README.md).

## Ograniczenia pomiaru

- `trudnosc_float` jest oceną analityczną, nie wagą. Zakres 0,03–0,63;
  rozkład B/E/M/H/V/U: 44/426/1208/108/0/0. Kalibracja pozostaje
  `uncalibrated` (`panel_D=0.5`, `a=0.0`); przed zmianą wag potrzeba panelu
  co najmniej ośmiu modeli i rozdzielenia wag.
- `self_grade_weight_in_ranking=0.0`. Jeden przebieg na zadanie nie mierzy
  zmienności dekodowania. Pokrycie bootstrapu, zwłaszcza przy asymetrii,
  wymaga osobnej walidacji (A48/A49/A56/A66). Korekta grup nie jest korektą
  między parami modeli; dla więcej niż dwóch modeli wskazuje się konkretną parę.
- Zgodność wzorca z własnym graderem nie potwierdza poprawności rubryki.
  Semantyczna walidacja ocen i niezależna weryfikacja samooceny pozostają otwarte.
  Re-audyt rejestru A/B był mechaniczny i wybiórczy, nie potwierdził całego rejestru.
  Opisy narzędzi: [diagnostyki jakości](diagnostyki-jakosci-v3.md).

## Zapisane wyniki WSL

Pliki są w lokalnym `results/wsl/`, ignorowanym przez Git. Wynik i RunSpec
znajdują się we wskazanym katalogu. Odłożona kolejka
`raporty_wsl/KOLEJKA_PRZEGLADU.json` pozostaje bez zmian; nie uruchamiać jej.

| Katalog przebiegu | Wynik | RunSpec | Zestaw |
|---|---|---|---|
| `20261130T230519Z-24448e54e7a1` | `bench-20261201-000728.json` | `runspec-aa9f9db1b8d5.json` | `ts-1cb9261eea01` |
| `20261126T110021Z-1daa4dccd3d8` | `bench-20261126-120106.json` | `runspec-f7b7750ee4e1.json` | `ts-24137baaf344` |
| `20261126T193704Z-650bf06028f5` | `bench-20261126-203758.json` | `runspec-1c10d9d8b211.json` | `ts-24137baaf344` |
| `20261127T013102Z-765a4e84f3ab` | `bench-20261127-023228.json` | `runspec-c341e597fa34.json` | `ts-24137baaf344` |

- Przebieg bieżącego zestawu: **1786/1786 ocenionych**, bez pominięć
  infrastrukturalnych; 192 odpowiedzi mają `finish_reason=length`. Pliki
  deklarują `two-channel-default`, `isolated`,
  `unsafe_exec=false` i kod wyjścia 0. ID RunSpec, plan oraz hashe treści i
  rubryk są zgodne w sprawdzonych polach. To weryfikacja zapisu istniejącego
  przebiegu, nie ponowne wykonanie w WSL ani niezależna walidacja ocen.
- Trzy starsze wyniki nie deklarują znanego protokołu jakości. `merge` dwóch
  zapisów z 26 listopada zestawił 1786 par z grupami odtworzonymi z rejestru;
  `merge_identity=verified` nie dowodzi porównywalności (`publishable=false`).
- Wynik 7B z 27 listopada: 1785/1786 ocenionych, w tym 191 z `finish_reason=length`.
  `instr-json` to HTTP 400 bez odpowiedzi; przyczyny po stronie serwera nie ustalono.

Surowe wyniki, checkpointy, RunSpec i metadane WSL pozostają bez zmian.
Notatki robocze znajdują się w lokalnym `results/archiwum-notatek-v3-20261130.zip`.
Dawny katalog `implementacja_v3/` jest w lokalnym `results/archiwum-implementacja-v3-20261130.zip`:
pakiet zawiera `stan.json` i oryginalny ZIP z manifestem. Wewnętrzny ZIP zawiera
historyczną kolejkę, pierwotny JSON, CSV i `trudnosc.py`. Są to dane do odtworzenia
historii, nie zależności wykonawcze ani dane wymagane przez CI.
