"""Independently adjudicated follow-up witnesses for shards 07–10."""
import pytest

from localbench.quality import _evaluate
from localbench.scoring import PASS_THRESHOLD
from localbench.tasks import get_task


@pytest.mark.parametrize(('key', 'answer'), [
    ('js-async-await', 'A → B → C → D, ponieważ kod synchroniczny kończy się najpierw, callback obietnicy '
     'jest mikrozadaniem, a callback zegara trafia do późniejszego zadania.'),
    ('prog-async', 'Async zawiesza zadanie na oczekiwaniu, a pętla zdarzeń obsługuje wtedy inne zadania; '
     'wątki planuje system i mogą wykonywać się równolegle. Async pomaga przy wielu połączeniach '
     'oczekujących na odpowiedź. Długie obliczenia blokują pętlę, więc przenieś je na osobnego wykonawcę.'),
    ('edge-timezone', 'W Warszawie 29 marca 2026 po 01:59:59 następuje 03:00:00, więc lokalna 02:30 nie '
     'wyznacza chwili (luka DST). Po zweryfikowaniu czasu wejściowego zapisuj chwilę w UTC razem '
     'z informacją o strefie, jeśli będzie potrzebna do prezentacji.'),
    ('orm-u-wspolbieznosc-optymistyczna', 'Sprawdź, czy bieżące wartości wszystkich odczytanych pól są '
     'nadal równe tym z odczytu. Umieść ten warunek razem z identyfikatorem w UPDATE. Jeśli '
     'zmodyfikowano zero wierszy, zgłoś konflikt zamiast nadpisywać i pozwól porównać dane oraz scalić.'),
    ('c-v-scanf-i-niezainicjalizowana-zmienna', 'Gdy konwersja nie powiedzie się, scanf zwraca 0 albo EOF i '
     'nie zapisuje n. Odczyt niezainicjalizowanej wartości nie jest poprawny i wynik optymalizacji nie '
     'stanowi gwarancji. Jeśli scanf zwróci coś innego niż 1, zakończ tę gałąź komunikatem o błędzie, '
     'a n odczytaj wyłącznie po udanej konwersji.'),
    ('prawd-v-kowariancja-zero-nie-znaczy-niezaleznosci', 'Niech X przyjmuje −2, 0, 2 z równymi '
     'prawdopodobieństwami, a Y = X². E[X]=E[XY]=0 oraz E[Y]=8/3, więc kowariancja wynosi 0. Tymczasem '
     'P(Y=4 | X=2)=1, ale P(Y=4)=2/3. Związek jest nieliniowy: znając X, znamy Y.'),
    ('stat-hard-6-przedzial', 'B\n\nW wielokrotnie powtórzonym losowaniu około 95% tak skonstruowanych '
     'przedziałów obejmowałoby parametr. A odwraca role losowych granic oraz niezmiennego parametru: '
     'dla już uzyskanych granic pokrycie nastąpiło albo nie. C dotyczy pojedynczych pomiarów z populacji, '
     'a nie wartości parametru.'),
    ('ts-h-wyczerpujaca-unia', 'Zrób osobny warunek `if` na każdą z trzech wartości `kind` i w każdym '
     'zwróć wynik. Po tych warunkach przekaż pozostałą wartość do `assertNever(x: never)`. Po dodaniu '
     'czwartego członu jego typ nie zawęzi się do never, więc wywołanie da błąd kompilacji.'),
    ('rest-v-201-202', 'Zwróć 202 Accepted z `Content-Type: application/json` i ciałem z adresem monitora '
     'operacji. Klient odpytuje ten adres z ograniczoną częstotliwością; monitor podaje status i po '
     'sukcesie URI utworzonego zasobu. Nie obiecuj zakończenia na podstawie samego przyjęcia do przetwarzania.'),
    ('cs-nullable', '```csharp\npublic static string FormatName(string? first, string? last)\n{\n'
     '    string a = first?.Trim() ?? "";\n    string b = last?.Trim() ?? "";\n'
     '    if (a.Length == 0) return b;\n    if (b.Length == 0) return a;\n'
     '    return $"{a} {b}";\n}\n```'),
    ('cs-h-struktura-vs-klasa', '`struct` to typ wartościowy: parametr to kopia danych, więc zmiana pola '
     'dotyczy tylko tej kopii. `class` to typ referencyjny: przekazana kopia odwołania nadal wskazuje tę '
     'samą instancję, więc modyfikacja jej pola jest widoczna u wywołującego.'),
    ('powerbi-v-relacja-nieaktywna', 'Kierunek propagacji ustawia właściwość Cross filter direction. '
     'Relacja jeden-do-wielu z Single przekazuje filtr z tabeli wymiaru do faktów, nie w przeciwną stronę. '
     'Jeśli segmentator jest z faktów, a wizual używa wymiaru, sam ten układ wyjaśnia brak reakcji; '
     'odwróć role pól albo świadomie zmień model.'),
    ('wcf-bindingi', 'basicHttpBinding: SOAP 1.1 nad HTTP/S, zgodność ze starszymi klientami ASMX; wybór dla '
     'prostego interoperacyjnego kontraktu. wsHttpBinding: SOAP 1.2, standardy WS-* z opcjami bezpieczeństwa '
     'i niezawodnej sesji; gdy interoperujący klient ich potrzebuje. netTcpBinding: zwykle wydajna binarna '
     'komunikacja TCP pomiędzy zgodnymi klientami i usługami WCF; dobór zależy od zgodności środowiska '
     'i wymagań ochrony.'),
])
def test_correct_independent_alternative(key, answer):
    task = get_task(key)
    assert task is not None
    assert _evaluate(task, answer)[0] == 1.0


@pytest.mark.parametrize(('key', 'answer'), [
    ('ef-podstawy', 'DbContext daje dostęp do tabel przez DbSet i koordynuje tracking oraz zapis zmian. '
     'Przy zapytaniach tylko do odczytu można wyłączyć śledzenie, aby ograniczyć koszt '
     'przechowywania wpisów o encjach.'),
    ('ef-podstawy', 'DbContext udostępnia DbSet i zapis zmian. Dla odczytu z mniejszym kosztem pamięci '
     'wyłącz tracking metodą UseQueryTrackingBehavior(QueryTrackingBehavior.TrackAll).'),
    ('stat-h-srednia-a-mediana-dochnen', 'Średnia wynosi 7600 zł, a mediana 5000 zł. Po posortowaniu wartość '
     'środkowa lepiej opisuje typową płacę, bo jest odporna na skrajną pensję prezesa.'),
    ('pbi-pulapka-dax-filtr', 'W tym samym kontekście filtru licznik i mianownik sumują identyczne wiersze. '
     'Całkowity mianownik: `Udzial = DIVIDE([Kwota], CALCULATE([Kwota], ALLSELECTED(Produkt[Kategoria])))`; '
     'to daje udział w całej sprzedaży bez względu na segmentator kategorii.'),
    ('pbi-pulapka-dax-filtr', 'Kontekst filtru jest taki sam. Wzór to '
     '`DIVIDE([Kwota], CALCULATE([Kwota], ALLSELECTED(Produkt)))`, a ALL(Produkt) nie używamy.'),
])
def test_missing_or_wrong_required_result(key, answer):
    task = get_task(key)
    assert task is not None
    assert _evaluate(task, answer)[0] < PASS_THRESHOLD
