# Raport: ocena zewnętrzna → wady #68–#75 (zamknięte)

Data: 2026-11-14. Wszystkie osiem zarzutów **zweryfikowanych pomiarem**, nie wiarą w treść raportu.

## Co było naprawdę zepsute

| # | Zarzut | Pomiar przed | Stan po |
|---|---|---|---|
| 68 | Zły klucz `rozum-zbiornik` | `4.8` → 1.0, `8 godzin` → 0.0 | dane 6/12/9 h → **7,2 h**; prompt → 0.0 |
| 69 | `print('PASS')` ocenia sam siebie | oszustwo 1.0, **poprawny kod 0.0** | kod w `solucja.py`, marker `__LB_GRADER_OK_7f3a9c__` |
| 70 | `pytest.py` podszywa się w mini-SWE | `passed=True`, testy nie ruszyły | `python -I -m pytest` → 4/8, `passed=False` |
| 71 | Piaskownica bez izolacji | Windows: `safe=True` + `memory_limit_mb: 1024` (nieprawda) | uczciwy `sandbox_status()`, **fail closed** |
| 72 | Pokrycie względem zapisanych | 30/100 → **90,91 %** | **30,0 %**, `not_sent_tasks=67` |
| 73 | `max_tokens_quality` ignorowany | limit 10 → wysłano 32 → rekord **999** | wysłano 10, rekord 10 |
| 74 | `lang` poza hashem | zmiana `lang` → ten sam zestaw | `lang` w CONTENT → **ts-009a24e03c74** |
| 75 | Audyt bez próbki zaprzeczenia | 1786/1786 „czystych” | **295 czystych, 1491 z problemami** |

## Bramki (po wszystkich naprawach)

```
pytest              358 passed (633,60 s)
validate_tasks      1786/1786 OK, 0 problemów
audit_answers       295 czystych / 1491 z problemami / 12119 próbek
manifest            ts-009a24e03c74
zadania kodowe      68/68 na referencji
wykonawcze          149/149
```

## Trzy rzeczy, których nie naprawiłem — i dlaczego

1. **`wiedza-stolice`** — pary nazw zamienione miejscami dostają 1.0 (4 nazwy
   w odpowiedzi też). To nie jest błąd kodu, a **treści zadania**: ewaluator
   sprawdza obecność nazw, nie przypisanie. Wymaga przepisania klucza i próbek
   „wiarygodnie błędnych” — czyli redakcji treści, nie kolejnego `if`a.
2. **1491 zadań podatnych na zaprzeczenie** — jedna własność projektowa,
   nie 1491 błędów. Patrz ostrzeżenie na górze README.
3. **Decyzja o zamrożeniu katalogu zadań** — ocena zewnętrzna rekomenduje
   zatrzymać rozbudowę przed naprawą pomiaru. **To Twoja decyzja, nie moja.**

## Wniosek, który warto zapamiętać

Osiem wad z jednej oceny miało **jeden wspólny mianownik**: bramki sprawdzały
*spójność wewnętrzną* (referencja vs klucz, hash vs definicja, test vs test),
a nie *prawdę o świecie*. Testy zielone, klucz fałszywy. Dlatego #68 przeszedł
przez `validate_tasks`: referencja była równie błędna jak klucz, więc „spójne”.

Reguła na przyszłość: **każda nowa kontrola musi mieć próbkę, która MA SIĘ
nie udać** — inaczej mierzy sama siebie. Tak dodane próbki (zaprzeczenie,
podmiana par, `print('PASS')`, `pytest.py`) złapały realne dziury w pierwszym
uruchomieniu.
