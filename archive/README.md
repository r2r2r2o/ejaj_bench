# Archiwum — praca zachowana, nie usunięta

Ocena zewnętrzna (`uploads/llm-bench-assessment.txt`, P2):

> „The root contains a diverging nested llm-bench copy and an obsolete
> `localbench/tasks.py` alongside the active `localbench/tasks/` package."
>
> „Canonicalize the source tree **without deleting unreviewed work**, establish
> version control for the supplied folder, package the application with a
> reproducible environment, separate platform-independent and optional-toolchain
> tests, and gradually extract scheduling/storage/presentation."

Zasada tej partii (#87): **nic nie znika**. Pliki, które przestały być częścią
uruchamianego drzewa, są przenoszone tutaj wraz z hashem zawartości. Dzięki
temu `localbench/` jest jednoznaczne, a historia pozostaje do wglądu.

## `legacy/tasks.py`

| | |
|---|---|
| dawna ścieżka | `localbench/tasks.py` |
| obecna ścieżka | `archive/legacy/tasks.py` |
| linie / bajty | 440 / 17066 |
| SHA-256 | `f84fe3a8f206791539130af1c4309b27f116bd1cf7da22f0bc504128121193b8` |

Dlaczego był martwy: Python rozwiązuje `localbench.tasks` jako **pakiet**
(`localbench/tasks/__init__.py`) zanim sięgnie po moduł `localbench/tasks.py`.
Zmierzone przed przeniesieniem:

```
import localbench.tasks as t
t.__file__  -> .../localbench/tasks/__init__.py
hasattr(t, "__path__") -> True
len(t.TASKS) -> 1786
```

Czyli 440 linii zawierało **stary, nieużywany rejestr** (m.in. własne
`get_tasks()` i `build_user_prompt()`), który przy czytaniu kodu udawał
aktywną definicję zadań. To dokładnie „obsolete ... alongside the active
package" z oceny. Po przeniesieniu import nadal wskazuje na pakiet i nadal
daje 1786 zadań; `manifest.json` obok pozwala zweryfikować, że plik nie został
zmieniony.

## Zagnieżdżona kopia `llm-bench/` — ustalenie dla tego workspace

Ocena opisywała drzewo z Windows (`W:/bench/llm-bench/`), gdzie „Comparing root
localbench/tests Python files against the nested copy: 116 identical, seven
different". **W dostarczonym workspace takiej kopii nie ma.** Zweryfikowane:

* `/home/user/llm-bench/` jest jedynym drzewem projektu (brak
  `llm-bench/llm-bench/`),
* `localbench/` ma 123 pliki `.py`; porównanie SHA-256 wszystkich plików
  źródłowych w drzewie (z pominięciem `node_modules`, `kotlinc`, `results`,
  `__pycache__`) znalazło **0 identycznych duplikatów**,
* `tools/tasks_version.py` nie jest duplikatem logiki — to 119-liniowa
  otoczka CLI importująca `localbench.tasks_version` (431 linii).

Nie ma więc czego „konsolidować" przez kasowanie kopii. Zamiast tego
sklasyfikowano `tools/` w `tools/README.md` (bramki / biblioteki importowane
przez testy / generatory danych / audyty jednorazowe), żeby następna osoba nie
musiała zgadywać, który z 40 skryptów jest aktywny.

## Co NIE zostało przeniesione i dlaczego

`tools/etap35_data/` wygląda na zbiór jednorazowych skryptów, ale jest
**aktywnym źródłem danych** dla `localbench/tasks/etap35_h.py`,
`etap35_v.py` i `etap35_u.py` — opisują to `README.md` („Tagi `statyczna`
ginęły przy regeneracji") oraz `docs/przewodnik.md` §etap 35. Usunięcie albo
przeniesienie zepsułoby reprodukowalność 173 zadań. Zostaje na miejscu.

Pozostałe skrypty w `tools/` też zostają: część jest importowana wprost przez
`tests/test_localbench.py` (`tools.audit_answers`, `tools.audit_max_tokens`,
`tools.podnies_max_tokens`, `tools.tasks_version`). Zgodnie z „without deleting
unreviewed work" nie wyrzucamy ich, tylko opisujemy.
