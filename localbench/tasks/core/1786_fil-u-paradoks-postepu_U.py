"""fil-u-paradoks-postepu — Logika: paradoks Soritesa

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _logika(prawda: list[str], falsz: list[str] | None = None,
            konkluzje: list[str] | None = None):
    """Ocena odpowiedzi filozoficznej: poprawny wniosek + ZAWARTOŚĆ uzasadnienia.

    Poprzednia wersja miała tylko dwie role: „fraza poprawna” i „fraza błędna”.
    Efekt był groźny: prompt, który naturalnie nazywał pojęcie („gilotyna Hume'a”,
    „„jest” vs „powinno być””), trafiał w grupę poprawną i dostawał 1.00 za
    przepisanie treści zadania — 12 zadań filozofii było „zdanych za darmo”.

    Teraz są DWIE warstwy:
      * `prawda`   — frazy poprawnego WNIOSKU (co najmniej jedna musi paść),
      * `falsz`    — frazy dyskwalifikujące (typowy błąd),
      * `konkluzje`— frazy UZASADNIENIA, których w prompcie NIE MA (pojęcia
                     techniczne, nazwy własne teorii). Bez nich odpowiedź nie
                     jest pełna, więc sam przepisany prompt nie wystarcza.

    Gdy `konkluzje` nie są podane, zachowanie jest zgodne ze starym (jedna grupa).
    """
    falsz = falsz or []
    konkluzje = konkluzje or []

    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        low = (text or "").lower()
        if len(low.strip()) < 5:
            return 0.0, "brak odpowiedzi"
        zle = [f for f in falsz if f.lower() in low]
        if zle:
            return 0.0, f"błędny wniosek: {zle[0]}"
        if not any(p.lower() in low for p in prawda):
            return 0.0, "brak poprawnego wniosku"
        if not konkluzje:
            return 1.0, "poprawnie (wniosek)"
        traf = [k for k in konkluzje if k.lower() in low]
        score = (1 + len(traf)) / (1 + len(konkluzje))
        brak = [k for k in konkluzje if k.lower() not in low]
        return round(score, 2), ("ok" if not brak else "brak uzasadnienia: " + ", ".join(brak[:4]))

    _ev.kind = "logika"      # type: ignore[attr-defined]
    _ev.konkluzje = konkluzje  # type: ignore[attr-defined]
    return _ev

_T: list[Task] = [
    Task(key="fil-u-paradoks-postepu", domain="filozofia", difficulty=5,
             title="Logika: paradoks Soritesa",
             prompt=(
                 "1 ziarno nie tworzy kupy. Jeśli n ziaren nie tworzy kupy, to n+1 też nie. "
                 "Zatem żadna liczba ziaren nie tworzy kupy. Gdzie leży błąd i jakie dwa "
                 "rozwiązania proponuje logika nieklasyczna?"
             ),
             max_tokens=700,
             evaluator=_logika(["nieostr", "granic", "wielowartośc", "stopniow", "rozmyty",
                                "fuzzy", "sorites"],
                               ["nie ma błędu", "kupa nie istnieje"]),
             solution="Błąd to przyjęcie bezwarunkowej tolerancji: dla każdego n dodanie ziarna rzekomo nigdy nie zmienia statusu kupy. Logika rozmyta stopniuje przynależność, a superwaluacjonizm dopuszcza luki prawdziwościowe dla przypadków granicznych. Epistemicyzm to alternatywa klasyczna: granica istnieje, ale jej nie znamy.",
             expect="Nieograniczona tolerancja prowadzi do paradoksu; logika rozmyta i superwaluacjonizm to różne nieklasyczne podejścia.")
]


def fill() -> None:
    register(_T)
