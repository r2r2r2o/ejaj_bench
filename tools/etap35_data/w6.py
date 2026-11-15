# -*- coding: utf-8 -*-
"""Ostatnie 2 zadania U: powerbi i nhibernate (by dociagnac do 5)."""

OSTATNIE = [
    (
        'powerbi-u-context-transition',
        'powerbi',
        'Power BI: przejście kontekstu wiersza (U)',
        ('Miara używa kolumny tej samej tabeli w funkcji agregującej i zwraca sumę całej tabeli, a nie '
 'wartość dla wiersza. Co dzieje się z kontekstem i jak to poprawić?'),
        [['kontekst wiersza', 'kontekst wierszy', 'row context', 'kontekście wiersza'],
 ['kontekście filtra', 'kontekscie filtra', 'kontekst filtru', 'funkcje agregujące'],
 ['calculate', 'calculate('],
 ['samodzieln', 'alone', 'sam kontekst', 'nie przechodzi', 'nie jest przechodz']],
        ('W obliczanej kolumnie istnieje KONTEKST WIERSZA, ale funkcje agregujące liczą w KONTEKŚCIE '
 'FILTRA — a ten sam z siebie nie wie o bieżącym wierszu, więc suma wychodzi z całej tabeli. To '
 'jest PRZEJŚCIE KONTEKSTU: zachodzi tylko wtedy, gdy użyje się CALCULATE (albo funkcji '
 'równoważnej), która zamienia kontekst wiersza na filtr. Bez tego agregacja jest liczona „obok” '
 'wiersza. Poprawka: opakować wyrażenie w CALCULATE z warunkiem po kluczu wiersza albo użyć '
 'relacji i funkcji, która sama przenosi kontekst. Odwrotny problem: w miarach kontekst wiersza '
 'nie istnieje, więc odwołanie do kolumny bez agregacji daje błąd. Zasada: kontekst wiersza SAM '
 'nie przechodzi w filtr — trzeba go przejść jawnie.'),
    ),
    (
        'nhibernate-u-sesja-a-watki',
        'nhibernate',
        'NHibernate: sesja współdzielona między wątkami (U)',
        ('Aplikacja używa jednej sesji na cały proces i pod obciążeniem zwraca dane z niewłaściwych '
 'żądania. Jak działa sesja i jak ją poprawnie zorganizować?'),
        [['sesja nie jest', 'nie jest bezpieczn', 'nie jest watko', 'not thread-safe', 'wątkowo'],
 ['na żądanie', 'na zadanie', 'per request', 'na wątek', 'na watku'],
 ['cache', 'pamięci podręcznej', 'pamieci podrecznej', 'identity map', 'bufor'],
 ['zamkn', 'usun', 'dispose', 'sprząt', 'sprzat', 'zwoln']],
        ('SESJA nie jest wątkowo bezpieczna: trzyma wewnętrzny CACHE (mapę tożsamości) i stan jednostek, '
 'więc współdzielona między WĄTKAMI zwraca dane z innych żądań i psuje śledzenie zmian. Poprawnie: '
 'jedna sesja na ŻĄDANIE (albo na jednostkę pracy), otwierana i zamykana w tym samym wątku, '
 'najlepiej w transakcji obejmującej całą operację. Po zakończeniu sesję trzeba ZAMKNĄĆ i zwolnić, '
 'żeby CACHE nie rósł, a połączenie wróciło do puli. Kontekst wątku (np. kontekst żądania) jest '
 'dobrym miejscem na trzymanie sesji, ale nie pole statyczne ani singleton. Zasada: sesja to '
 'jednostka pracy, nie globalny obiekt aplikacji.'),
    ),
]
