# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prog-u-wspoldzielony-licznik-watki
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_python_dane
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
"""prog-u-wspoldzielony-licznik-watki — Programowanie: 1000 wątków i brakujące 300 zliczeń (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="prog-u-wspoldzielony-licznik-watki", domain="programowanie",
             level=6,
             title="Programowanie: 1000 wątków i brakujące 300 zliczeń (U)",
             prompt=(
                 "Cztery wątki zwiększają ten sam licznik 100 000 razy każdy. Po zakończeniu "
                 "licznik pokazuje 399 700 zamiast 400 000. Każdy wątek ma własną pętlę i kod "
                 "wygląda poprawnie. Wyjaśnij, dlaczego wynik jest mniejszy, i podaj dwie "
                 "poprawki o różnym koszcie."
             ),
             max_tokens=1100,
             evaluator=must_have([
                 ["odczyt", "przeczyt", "kopiuje", "do rejestru", "do pamieci", "do pamięci",
                  "pobiera"],
                 ["zapis", "zapisuje", "wpisuje", "odkłada", "odklada"],
                 ["między", "miedzy", "pomiędzy", "pomiedzy", "okno", "przeplot", "wywłaszcz"],
                 ["zgubion", "zgubion", "nadpis", "utrac", "utrac", "nie zapisa"],
                 ["atomow", "atomic", "compare-and-swap", "fetch_add", "mutex", "blokad",
                  "synchronizacj"],
             ]),
             solution=(
                 "Zwiększanie licznika to trzy KROKI, nie jeden: ODCZYT wartości, dodanie "
                 "jedynki i ZAPIS z powrotem. Jeśli wątek zostanie WYWŁASZCZONY MIĘDZY "
                 "ODCZYTEM a ZAPISEM, drugi wątek zrobi to samo na tej samej starej wartości i "
                 "jeden z ZAPISÓW NADPISZE drugi — ZGUBIONA aktualizacja. Przy 400 000 operacji "
                 "i czterech wątkach takich przeplotów jest kilkaset, stąd 399 700. Kod "
                 "wygląda poprawnie, bo `licznik += 1` jest jedną linijką — ale w JĘZYKU "
                 "źródłowym to nie jedna OPERACJA atomowa. Poprawki o różnym KOSZCIE: (1) "
                 "MUTEX / BLOKADA — poprawna i prosta, ale każdy wątek czeka, więc przy dużym "
                 "ruchu to wąskie gardło; (2) OPERACJA ATOMOWA — `std::atomic<int>::fetch_add`, "
                 "`Interlocked.Increment`, `atomic.AddInt64` — realizowana sprzętowo jako "
                 "COMPARE-AND-SWAP albo instrukcja add, bez blokady systemowej, znacznie "
                 "szybsza i odporna na przeplot. Wersja jeszcze lepsza, gdy to możliwe: każdy "
                 "wątek liczy lokalnie, a wyniki sumuje się raz na końcu — eliminuje "
                 "współzawodnictwo o cache. Warto też pamiętać o barierach pamięci i o tym, że "
                 "`volatile` NIE zapewnia atomowości — to najczęstsza błędna „poprawka”."
             ),
             expect="""Odczyt–modyfikacja–zapis nie jest atomowy; przeplot gubi aktualizacje. Mutex (wolniejszy) lub atomic fetch_add (szybszy).

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: zgubion, zgubion, nadpis, utrac, utrac, nie zapisa.""")
]


def fill() -> None:
    register(_T)
