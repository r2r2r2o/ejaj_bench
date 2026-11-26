# Eksperymentalna integracja F0245

Osobna kopia `localbench`, bez zmian w aktywnym repozytorium. Po wstępnym podłączeniu evaluatorów kompletnej sekwencji testy rzeczywistego rejestru dały 6 passed i 2 xfailed (`tests/test_f0245_integrated.py`). Xfail dotyczą jawnego odrzucenia poprawnej sekwencji w tekście po wyniku. Parser jest ograniczony do wybranych formatów i nie rozumie ogólnie negacji. Nie przenosić bez decyzji o obsłudze tych ryzyk, sprawdzenia współdzielonych plików, uaktualnienia manifestu i szeregowej pełnej bramki.

Aktualizacja: dwa pierwotne przypadki negacji wyniku naprawiono w izolacyjnej kopii; obecnie 10 passed, 2 xfailed. Pozostałe dwa xfail dotyczą innych parafraz jawnego zaprzeczenia wyniku. Nie jest to pełna semantyczna walidacja ani integracja.
