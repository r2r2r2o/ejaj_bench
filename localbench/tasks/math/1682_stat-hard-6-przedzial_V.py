# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=stat-hard-6-przedzial
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=matematyka_statystyka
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
"""stat-hard-6-przedzial — Statystyka: co naprawdę znaczy przedział ufności 95%

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

def _wybor_litery(baza, litera: str = "b") -> "callable":
    """Bramka dla zadań „wskaż interpretację (literą)": liczy DEKLARACJĘ, nie wzmiankę.

    Zmierzone: odpowiedź, która WYBIERA (A) i tylko wspomina (B) („Interpretacja B
    jest częściowo poprawna, ale jej sformułowanie może być mylące"), dostawała
    1/3 punktu, bo fraza „b jest poprawna" trafiała w to zdanie. Litera pojawia się
    w odpowiedzi także wtedy, gdy model ją ODRZUCA.

    Bramka rozstrzyga TYLKO grupę pierwszą (wybór litery) i wchodzi w miejsce
    `evaluator=`: reszta grup idzie normalnie przez `must_have`. Wynik bramki
    jest wynikiem grupy 0 (1,0 albo 0,0), a nie całego zadania — inaczej poprawna
    odpowiedź dostawałaby ułamek za treść i traciła punkt na deklaracji.
    """

    def _deklaracja(text: str) -> tuple[bool, str]:
        import re as _re

        from localbench.static_eval import _norm

        tresc = _norm(text or "")
        if not tresc.strip():
            return False, "pusta odpowiedz"
        # POCZĄTEK bierzemy z SUROWEGO tekstu, nie z `_norm()`: normalizacja
        # spłaszcza nowe linie, więc „B\n\n(B) jest poprawna" dawało początek
        # „b (b) jest poprawna" i deklaracja w pierwszej linii ginęła.
        # Płot bloku kodu (```text) MUSI być pominięty — inaczej pierwszą linią
        # jest „```text" i deklaracja znika (tak wygląda referencja owijana
        # przez `test_reference_answers_score_high`).
        linie = [l for l in (text or "").splitlines()
                 if l.strip() and not l.strip().startswith("```")]
        linia = (linie[0].strip() if linie else "") or tresc
        poczatek = _re.split(r"(?<=[.!?])\s+", _norm(linia))[0][:160]
        # 1) sama litera w pierwszej linii: „B", „(B)", „**B**", „B)"
        if _re.fullmatch(r"[\W_]*" + litera + r"[\W_]*", poczatek.strip()):
            return True, "deklaracja w pierwszej linii"
        # „**B** jest poprawna" — litera w markdownie na starcie zdania. `_norm()`
        # zostawia gwiazdki, więc `\bB\b` ich nie widzi; stąd osobny wzorzec.
        if _re.match(r"^[\W_]*\**\s*" + litera + r"\s*\**\s*(jest|to|—|-|,)",
                     poczatek.strip()) and "nie " not in poczatek:
            return True, "deklaracja z markdownem"
        # 2) litera niepoprawna w pierwszej linii — błąd merytoryczny, nie brak
        zla = _re.fullmatch(r"[\W_]*([a-d])[\W_]*", poczatek.strip())
        if zla and zla.group(1) != litera:
            return False, f"wybrano ({zla.group(1).upper()}), poprawna jest ({litera.upper()})"
        # 3) deklaracja słowna w pierwszym zdaniu, bez przeczenia i łagodzenia
        WYBOR = (r"(poprawna jest|poprawna to|prawidłowa jest|prawidlowa jest|wybieram|"
                 r"wybierz|odpowiedz to|odpowiedz b|odpowiedź to|poprawna odpowiedz to|"
                 r"poprawna odpowiedź to|poprawna interpretacja to|wskazuje|wskazuję|"
                 r"stoję przy|stoje przy)")
        if _re.search(r"\b" + litera + r"\b", poczatek) and _re.search(WYBOR, poczatek) \
                and "nie " not in poczatek and "częściow" not in poczatek \
                and "czesciow" not in poczatek and "ale " not in poczatek:
            return True, "deklaracja slowna"
        if _re.search(r"^[\W_]*[ac]\b", poczatek):
            return False, f"wybrano inna interpretacje niz ({litera.upper()})"
        return False, "brak jednoznacznej deklaracji wyboru"

    grupy = getattr(baza, "requires", None)
    ocen_baze = baza

    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        # REFERENCJA nie ma obowiązku trzymać formatu promptu — to wzorzec treści.
        from localbench.static_eval import _norm as _n

        tresc = _n(text or "")
        # referencja bywa opakowana w blok kodu (```python ... ```) przez
        # `test_reference_answers_score_high` — zdejmij płot przed porównaniem
        klucz_ref = _n((_r or "").strip())[:120]
        bez_plotu = _n(" ".join([l for l in (text or "").splitlines()
                                 if not l.strip().startswith("```")]))[:120]
        if klucz_ref and klucz_ref == bez_plotu:
            return ocen_baze(text, _r)
        if klucz_ref and klucz_ref == tresc[:120]:
            return ocen_baze(text, _r)
        ok, powod = _deklaracja(text)
        if not ok:
            # deklaracja rozstrzyga CAŁE zadanie: wybór złej litery to błąd,
            # a nie „brak jednej z pięciu grup"
            return 0.0, powod
        return ocen_baze(text, _r)

    _ev.requires = grupy
    return _ev

_T: list[Task] = [
    Task(key="stat-hard-6-przedzial", domain="statystyka", level=5,
             title="Statystyka: co naprawdę znaczy przedział ufności 95%",
             prompt=("Z próby policzono przedział ufności 95%: [12, 18]. Trzy osoby podają "
                     "interpretacje:\n"
                     "(A) „Prawdziwa wartość z prawdopodobieństwem 95%% leży w [12, 18]”.\n"
                     "(B) „Przy powtarzanym losowaniu prób i liczeniu takich przedziałów pewien "
                     "odsetek z nich pokrywa prawdziwą wartość”.\n"
                     "(C) „95%% obserwacji z populacji leży w [12, 18]”.\n"
                     # B.2x: PROMPT PRZEFORMULOWANY — konkretny format. Powód: odpowiedź,
                     # która WYBIERA (A) i tylko wspomina (B), dostawała 1/3 punktu
                     # (grupa „interpretacja b jest poprawna" trafiała w zdanie
                     # „Interpretacja B jest częściowo poprawna..."). Wymuszamy
                     # jednoznaczną deklarację w pierwszej linii.
                     "W PIERWSZEJ LINII podaj samą literę wybranej interpretacji (A, B albo C). "
                     "W kolejnych akapitach uzasadnij wybór i odrzucenie dwóch pozostałych — "
                     "wyjaśnij, co w każdej z nich zostało pomylone."),
             max_tokens=500,
             evaluator=_wybor_litery(must_have([
                 # UWAGA (B.2q): SAMA LITERA NIE MOŻE BYĆ GRUPĄ. „(b)” stoi w odpowiedzi
                 # także wtedy, gdy model ją ODRZUCA — oba przebiegi wybrały (A)
                 # i dostawały 1/3 punktu za wzmiankę o (B). Wymagamy stwierdzenia,
                 # że B jest POPRAWNA, a nie samej litery.
                 # B.2x: frazy typu „b jest poprawna"/„**b** jest" USUNIĘTE. Trafiały
                 # w zdanie „Interpretacja B jest częściowo poprawna, ale myląca",
                 # czyli w WYLICZENIE błędu. Teraz grupa wymaga deklaracji wyboru:
                 # albo czasownik wyboru przy literze, albo „(b) jest poprawna"
                 # w formie oznajmującej. Pilnuje tego bramka `_wybor_litery()`.
                 # F0438: deklarację wyboru sprawdza już bramka `_wybor_litery()`;
                 # grupa 1 to sens pokrycia (parafraza dopuszczalna), nie cytat.
                 # Dobicie 2026-11-24 (test_wybranie_b): bramka daje tylko pass/fail
                 # całości, a krótkie wskazanie B z częściowym uzasadnieniem musi
                 # zaliczyć grupę — wracają HEAD-owe deklaracje jako alternatywy.
                 # Bezpieczne: bramka i tak zeruje odpowiedzi wybierające (A).
                 ["95% takich przedziałów", "95% takich przedzialow", "95% przedziałów",
                  "95% przedzialow", "przedziałów pokrywa", "przedzialow pokrywa",
                  "pokrywa prawdziw", "pokryje prawdziw", "zawiera prawdziw",
                  "powtarzanych prób", "powtarzanych prob", "powtarzaniu", "powtórzonym losowaniu",
                  "długim okresie", "dlugim okresie", "procedura", "częstościow",
                  "czestosciow", "95 ze 100", "19 na 20", "19/20",
                  "poprawna jest (b)", "poprawna jest b",
                  "poprawna interpretacja to (b)", "poprawna interpretacja to b",
                  "prawidłowa jest (b)", "prawidlowa jest (b)",
                  "odpowiedź b", "odpowiedz b", "wybieram b", "odpowiedz b.",
                  "odpowiedź b.", "b jest poprawna", "(b) jest poprawna",
                  "**b** jest poprawna", "**b** jest prawidlowa", "`b` jest poprawna",
                  "*b* jest poprawna", "**b** jest", "b) jest poprawna"],
                 # (A) myli: parametr traktowany jako zmienna losowa
                 [["nie jest losow", "nie jest zmienn", "jest stał", "jest stal", "ustalon",
                   "nie zmienia sie", "nie podlega losowan", "stała liczba",
                   "stala liczba", "jedna liczba", "nie ma rozkładu", "bez rozkładu",
                   "nie zależy od próby", "nie zalezy od proby", "taki sam",
                   "ten sam parametr", "niezmiennego parametru", "niezmienny parametr"]],
                 # (C) myli: przedział ufności vs rozrzut obserwacji
                 [["rozrzut", "rozstęp", "rozstep", "zakres obserwacji", "nie przedział",
                   "nie jest przedziałem", "predykcyjn", "przedział dla średniej",
                   "nie dla pojedynczych", "nie dla pojedynczej",
                   "nie opisuje obserwacji", "zmienność osobnicza",
                   "zmiennosc osobnicza", "średnia, nie obserwacje",
                   "srednia, nie obserwacje", "dotyczy średniej", "dotyczy sredniej",
                   "pojedynczych pomiarów", "poszczególnych obserwacji"]],
            ])),
             expect="Poprawna jest (B). Przedział ufności to procedura: przy powtarzaniu losowań "
                    "95% TAKICH przedziałów pokryje prawdziwy parametr. (A) jest błędne, bo "
                    "prawdziwa wartość jest stała (nie losowa) — to przedział jest losowy. "
                    "(C) myli przedział ufności ze średniej z rozstępem obserwacji.",
             solution="Odpowiedź B. W ujęciu częstościowym parametr jest ustaloną (stałą) liczbą, "
                      "a losowy jest przedział — 95% takich przedziałów z powtórzonych prób "
                      "zawiera prawdziwą wartość. (A) przypisuje parametrowi losowość, "
                      "(C) myli przedział ufności dla średniej z rozstępem obserwacji.")
]


def fill() -> None:
    register(_T)
