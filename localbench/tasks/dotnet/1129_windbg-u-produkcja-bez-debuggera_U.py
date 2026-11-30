# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=windbg-u-produkcja-bez-debuggera
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_natywny_dotnet
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""windbg-u-produkcja-bez-debuggera — WinDbg: jak zbierać dane o awariach z produkcji

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="windbg-u-produkcja-bez-debuggera", domain="windbg", level=6,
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
