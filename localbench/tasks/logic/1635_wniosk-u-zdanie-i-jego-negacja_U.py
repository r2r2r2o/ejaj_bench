# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wniosk-u-zdanie-i-jego-negacja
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
"""wniosk-u-zdanie-i-jego-negacja — Wnioskowanie: zdanie i jego negacja są sprzeczne z faktami (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wniosk-u-zdanie-i-jego-negacja", domain="wnioskowanie",
             level=6,
             title="Wnioskowanie: zdanie i jego negacja są sprzeczne z faktami (U)",
             prompt=(
                 "Wiadomo, że dokładnie jedno z dwóch zdań jest prawdziwe:\n"
                 "  P: „Liczba 7 jest parzysta lub liczba 8 jest parzysta”.\n"
                 "  Q: „Liczba 7 jest parzysta i liczba 8 jest parzysta”.\n"
                 "Sprawdź oba, a potem wyjaśnij, dlaczego wersja z „lub” i wersja z „i” nie są "
                 "swoimi negacjami — i jak wygląda prawdziwa negacja zdania P."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["prawdziw", "prawda"],
                 ["fałsz", "falsz", "fałszyw"],
                 # Prompt NIE wymaga NAZWY prawa — wymaga wyjaśnienia. Odpowiedź
                 # 20261112-123120 podała oba prawa słownie („negacja z «lub»
                 # wymaga, aby oba warunki były fałszywe", „negacja z «i» wymaga,
                 # aby przynajmniej jeden był fałszywy") i słusznie nie dostała
                 # punktu tylko dlatego, że nie napisała „de Morgan". Nazwa jest
                 # jednym ze sposobów, nie warunkiem. Uwaga: _norm() usuwa
                 # diakrytyki, więc warianty piszemy bez ogonków.
                 ["de morgana", "de morgan", "demorgana", "prawa de",
                  "oba warunki byly falszywe", "oba warunki sa falszywe",
                  "przynajmniej jeden warunek byl falszywy",
                  "przynajmniej jeden warunek jest falszywy",
                  "negacja alternatywy", "negacja koniunkcji",
                  "zaprzeczenie alternatywy", "zaprzeczenie koniunkcji"],
                 ["nie jest parzysta", "nie jest parzyst", "nieparzyst", "nie jest"],
                 # B.2r: odpowiedź podała poprawną negację P, ale zapisała spójnik
                 # pogrubiony: „7 jest nieparzysta **i** liczba 8 jest nieparzysta”.
                 # Markdown zostaje w tekście, więc „i nie"/„koniunkcj" nie trafiały.
                 ["ani nie", "ani p", "ani q", "i nie", "konjunkcj", "koniunkcj",
                  "nieparzysta **i**", "nieparzysta *i*", "nieparzysta i liczba",
                  "∧", "koniunkcja zaprzeczen", "koniunkcja zaprzeczeń"],
             ]),
             solution=(
                 "P jest PRAWDZIWE (drugi człon: 8 jest parzysta), Q jest FAŁSZYWE (pierwszy "
                 "człon: 7 nie jest parzysta). Warunek „dokładnie jedno prawdziwe” jest więc "
                 "spełniony — i to jedyne, co z niego wynika. Sedno zadania jest w drugiej "
                 "części: „lub” i „i” NIE SĄ swoimi negacjami. Negacją koniunkcji nie jest "
                 "druga koniunkcja ze zmienionymi spójnikami, a negacją alternatywy nie jest "
                 "alternatywa zaprzeczeń — mówią to PRAWA DE MORGANA: ¬(p ∨ q) = ¬p ∧ ¬q oraz "
                 "¬(p ∧ q) = ¬p ∨ ¬q. Prawdziwa negacja P brzmi więc: „7 NIE JEST parzysta "
                 "I 8 NIE JEST parzysta” — czyli koniunkcja zaprzeczeń, a nie „7 jest "
                 "nieparzysta lub 8 jest nieparzysta” (to ostatnie jest prawdziwe akurat "
                 "tutaj, bo 7 jest nieparzysta, ale nie jest negacją P jako formuły). Typowy "
                 "błąd polega na tym, że ludzie negują zdanie, zaprzeczając każdej części "
                 "osobno i zostawiając spójnik — a trzeba zamienić spójnik. Wniosek "
                 "praktyczny: żeby zaprzeczyć warunkowi złożonemu, trzeba zmienić zarówno "
                 "zdania składowe, jak i spójnik; inaczej „negacja” bywa prawdziwa razem "
                 "z oryginałem, co od razu pokazuje, że negacją nie jest."
             ),
             expect="""P prawdziwe, Q fałszywe; negacją P jest „7 nieparzysta i 8 nieparzysta” — prawa de Morgana, nie zamiana lub↔i.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: ani nie, ani p, ani q, i nie, konjunkcj, koniunkcj, nieparzysta **i**, nieparzysta *i*, nieparzysta i liczba, ∧, koniunkcja zaprzeczen, koniunkcja zaprzeczeń.""")
]


def fill() -> None:
    register(_T)
