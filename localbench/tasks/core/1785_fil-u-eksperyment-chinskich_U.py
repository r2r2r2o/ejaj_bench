"""fil-u-eksperyment-chinskich — Filozofia umysłu: chiński pokój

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
    Task(key="fil-u-eksperyment-chinskich", domain="filozofia", difficulty=5,
             title="Filozofia umysłu: chiński pokój",
             prompt=(
                 "Chiński pokój Searle'a: osoba w pokoju manipuluje symbolami według reguł "
                 "i poprawnie odpowiada po chińsku, nie znając chińskiego. Searle: „to nie "
                 "jest rozumienie”. Wskaż najsilniejszy kontrargument (system reply) "
                 "i powiedz, czego ten spór NIE rozstrzyga."
             ),
             max_tokens=700,
             evaluator=_logika(["system", "nie rozstrzyga"],
                               ["rozstrzyga definitywnie", "searle ma ostatecznie rację"],
                               konkluzje=["intencjonalnoś", "inteligencj", "systemow"]),
             solution='Najsilniejsza odpowiedź obrońców maszyn to odpowiedź systemowa: rozumie cały układ — osoba plus reguły — a nie sama osoba. Spór NIE ROZSTRZYGA, czy maszyna ma świadomość; dotyczy INTENCJONALNOŚCI i tego, czy manipulowanie symbolami wystarcza na zachowanie przejawiające INTELIGENCJĘ.',
             expect="System reply: rozumie CAŁY system (osoba + reguły), nie osoba. "
                    "Spór nie rozstrzyga, czy maszyna ma świadomość — dotyczy intencjonalności "
                    "i tego, czy symulacja procesu = proces.")
]


def fill() -> None:
    register(_T)
