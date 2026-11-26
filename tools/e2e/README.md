# Przebiegi E2E na atrapie serwera

Dwa skrypty, które puszczają **cały rejestr (1786 zadań)** przez pełną ścieżkę oceny
(klient HTTP → serwer → `_evaluate` → wynik), podstawiając za model odpowiedzi
z góry ustalone. Nie potrzebują `llama-server`.

| Skrypt | Co podstawia | Oczekiwany wynik |
|---|---|---|
| `przebieg_pozytywny.py` | `solution` każdego zadania | **100,00%**, 0 zadań bez pełnego punktu |
| `przebieg_negatywny.py N` | wariant N z listy odmów/bełkotu | **0,000%**, 0 zadań z punktem |

Warianty `przebieg_negatywny.py`: `0` „Nie wiem.", `1` odmowa, `2` „lorem ipsum",
`3` „abc", `4` „42", `5` `print(1)`.

Pełny wynik (JSON per zadanie) ląduje w `results/e2e.json` (katalog `results/` jest
w `.gitignore`).

```bash
python3 tools/e2e/przebieg_pozytywny.py
for i in 0 1 2 3 4 5; do python3 tools/e2e/przebieg_negatywny.py $i; done
```

Po co to jest: `tools/validate_tasks.py` sprawdza zadania **osobno** i nie widzi,
że warunek negatywny („nie używa X") jest prawdziwy o dowolnym tekście — ani że test
zadania liczy wynik własnym regexem zamiast kodem modelu. Oba błędy wyszły dopiero
ze zasięgu tych skryptów. `przebieg_pozytywny.py` dopasowuje odpowiedź po **treści
ostatniej wiadomości użytkownika**, nie po kolejności — `run_quality` tasuje zadania,
a atrapa odpowiadająca „po kolei" podstawiałaby odpowiedzi innych zadań.

Uwaga: skrypty wykonują ocenę wykonawczą (kod/SQL/Logo w piaskownicy), więc wymagają
środowiska, w którym sonda izolacji przechodzi (`python -m localbench sandbox`) —
w przeciwnym razie zadania wykonawcze zostaną pominięte jako INFRASTRUKTURA i procent
w pozytywnym przebiegu nie będzie 100,00%.
