"""windbg-u-produkcja-bez-debuggera — WinDbg: jak zbierać dane o awariach z produkcji

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="windbg-u-produkcja-bez-debuggera", domain="windbg", difficulty=5,
             tags=["statyczna"],
             title="WinDbg: jak zbierać dane o awariach z produkcji",
             prompt=(
                 "Aplikacja działa u klientów i nie wolno podłączać do niej debuggera, a awarie "
                 "trzeba wyjaśniać. Opisz strategię zbierania wystarczających danych i jej "
                 "ograniczenia."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["zrzut", "dump", "pamiec", "pełn", "peln", "mini"],
                 ["konfiguracj", "włącz", "wlacz", "zapis", "katalog", "polityk", "rejestr"],
                 ["symbol", "pdb", "wersj", "kompilacj", "build", "archiw"],
                 ["rozmiar", "dysk", "obciążen", "obciazen", "narzut", "koszt", "wydajnośc"],
                 ["poufnośc", "poufnos", "dane osob", "wrazliw", "wrażliw", "szyfrowan", "przekazywan"],
             ]),
             solution=(
                 "Strategia: (1) WŁĄCZYĆ automatyczne ZRZUTY przy awarii przez KONFIGURACJĘ "
                 "systemu/REJESTR, z JEDNYM KATALOGIEM i POLITYKĄ rotacji; wybrać właściwy typ "
                 "(pełny zrzut pamięci jest ogromny, więc często wystarczy zrzut z danymi "
                 "wątków); (2) ARCHIWIZOWAĆ SYMBOLE i NUMERY KOMPILACJI — zrzut bez zgodnych "
                 "symboli jest bezużyteczny; (3) ograniczyć NARZUT: zrzuty tylko przy wyjątkach, "
                 "limit ROZMIARU i DYSKU, żeby awaria nie zapełniła dysku klienta; (4) zadbać o "
                 "PRZEKAZYWANIE i POUFNOŚĆ — zrzut zawiera dane osobowe i dane WRAŻLIWE, więc "
                 "potrzebna jest zgoda, SZYFROWANIE, kontrola dostępu i procedura usuwania. "
                 "Ograniczenia: zrzut pokazuje stan, nie historię — do przyczyny potrzebne są "
                 "LOGIKA i LOGI; nie każdą awarię da się odtworzyć; a gdy klient nie dostarczy "
                 "zrzutu, pozostaje analiza po objawach. Wniosek: skuteczność zależy od "
                 "przygotowania przed awarią, nie od umiejętności po."
             ),
             expect="Automatyczne zrzuty z konfiguracji, archiwum symboli, limity rozmiaru i dysku, szyfrowanie i zgody; zrzut to stan, nie historia.")
]


def fill() -> None:
    register(_T)
