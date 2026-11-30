# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=bledy-u-wycofanie-ktore-pogarsza
# verifier_kind=abstention
# execution_requirement=none
# capability_group=logika_rozumowanie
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
"""bledy-u-wycofanie-ktore-pogarsza — Błędy: wycofanie wdrożenia pogarsza awarię (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="bledy-u-wycofanie-ktore-pogarsza", domain="bledy", level=6,
             tags=["edge"],
             title="Błędy: wycofanie wdrożenia pogarsza awarię (U)",
             prompt=(
                 "Nowa wersja psuje płatności. Zespół natychmiast wraca do poprzedniej — i płatności "
                 "padają gorzej, bo nowa wersja zdążyła zapisać dane w formacie, którego stara nie "
                 "rozumie. Wyjaśnij, dlaczego rollback zawiódł, i jak projektować zmiany, żeby "
                 "wycofanie było bezpieczne."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["niekompatybiln", "niezgodn", "niezgodnos", "zgodności wstecz", "zgodnosci wstecz",
                  "wstecz zgodn", "wstecznej"],
                 ["migracj", "schemat", "format", "kontrakt"],
                 ["rozszerz", "rozszerzaj", "dodaj nowe", "expand", "dwie wersje", "oba formaty",
                  "jednocześnie", "jednoczesnie"],
                 ["rollback", "wycof", "cofni"],
                 ["dane", "zapisane", "zapisan", "istniejące", "istniejace"],
             ]),
             solution=(
                 "Rollback zawiódł, bo zmiana była NIEKOMPATYBILNA WSTECZ: nowa wersja zapisała "
                 "DANE w nowym FORMACIE (MIGRACJA schematu, nowy KONTRAKT), a stara wersja tego "
                 "formatu nie rozumie. Kod da się cofnąć, ale dane zostały już przekształcone — "
                 "i to one blokują wycofanie. Wzorzec naprawczy to zmiana dwufazowa: najpierw "
                 "ROZSZERZENIE (dodaj nowe pole/format, pisz OBA, czytaj elastycznie), potem "
                 "przełączenie zapisu, a usunięcie starego dopiero po oknie, w którym ROLLBACK "
                 "jest jeszcze możliwy. Zasada: każda zmiana schematu musi być zgodna z POPRZEDNIĄ "
                 "wersją aplikacji, bo wersje żyją jednocześnie. Warunek wstępny rollbacku: dane "
                 "ISTNIEJĄCE przed zmianą muszą pozostać czytelne."
             ),
             expect="""Zmiana niekompatybilna wstecz — nowy format/migracja blokuje starą wersję; wzorzec expand/contract, dwie wersje formatu jednocześnie.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: rollback, wycof, cofni, dane, zapisane, zapisan, istniejące, istniejace.""")
]


def fill() -> None:
    register(_T)
