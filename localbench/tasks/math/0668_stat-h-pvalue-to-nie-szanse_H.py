# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=stat-h-pvalue-to-nie-szanse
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
"""stat-h-pvalue-to-nie-szanse — Statystyka: p = 0,03 nie znaczy „3% szans” (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="stat-h-pvalue-to-nie-szanse", domain="statystyka", level=4,
             tags=["edge"],
             title="Statystyka: p = 0,03 nie znaczy „3% szans” (H)",
             prompt=(
                 "W badaniu porównano dwie metody leczenia i otrzymano p = 0,03. Autor pisze: "
                 "„jest 3% szans, że różnica wynika z przypadku”. Wyjaśnij, co naprawdę znaczy "
                 "ta liczba i jak błędna interpretacja zmienia wnioski."
             ),
             max_tokens=900,
             # F0441: gołe „szans"/„efekt" premiowały samą błędną tezę („3% szans",
             # „efekt duży"). Teraz: warunkowe sformułowanie ogona + jawne
             # odrzucenie błędnego odczytania + ogon „takie lub bardziej skrajne".
             evaluator=must_have([
                 ["null", "zerow", "brak różnic", "brak roznic", "braku różnic", "braku roznic"],
                 ["gdyby", "zakładając", "przy założeniu", "przy zalozeniu", "jeżeli hipoteza",
                  "jezeli hipoteza"],
                 ["prawdopodobieństwo uzyskania", "prawdopodobienstwo uzyskania",
                  "prawdopodobieństwo zaobserwowania", "prawdopodobienstwo zaobserwowania",
                  "prawdopodobieństwo danych", "prawdopodobienstwo danych",
                  "danych przy założeniu", "danych przy zalozeniu",
                  "wyniku przy założeniu", "wyniku przy zalozeniu",
                  "zgodność danych", "zgodnosc danych"],
                 ["zależy od liczebności", "zalezy od liczebnosci", "liczebnoś", "liczebnos",
                  "wielkość efektu", "wielkosc efektu", "korekt", "ile testów", "ile testow"],
                 ["nie mówi", "nie mowi", "nie znaczy", "nie jest prawdopodobieństwem",
                  "nie jest prawdopodobienstwem", "nie jest to prawdopodobieństwo",
                  "nie na pytanie", "błędn", "bledn", "odwraca", "myln",
                  "nie jest szansą", "nie jest szansa", "wiarygodn"],
                 ["takiej lub", "takich lub", "lub bardziej", "bardziej skrajn",
                  "co najmniej tak", "ekstremaln", "danych przy", "dane przy"],
             ]),
             solution=(
                 "p = 0,03 to prawdopodobieństwo uzyskania TAKIEJ lub bardziej skrajnej różnicy "
                 "PRZY ZAŁOŻENIU, że HIPOTEZA ZEROWA jest prawdziwa (czyli że naprawdę NIE MA "
                 "ŻADNYCH RÓŻNIC). Nie jest to prawdopodobieństwo, że hipoteza zerowa jest "
                 "prawdziwa — a już na pewno nie „szansa, że wynik jest dziełem przypadku”. "
                 "Interpretacja autora odwraca warunkowanie i dodatkowo sugeruje „3%”, czyli "
                 "liczbę, której ta wartość nie opisuje. Skutek: p-value zależy od liczebności i "
                 "przy ogromnej próbie nawet nieistotna różnica da p < 0,05, a przy małej — "
                 "prawdziwy efekt może go nie dać. Do wnioskowania potrzebne są: WIELKOŚĆ EFEKTU "
                 "z przedziałem ufności oraz wiedza o tym, ile testów wykonano (przy 20 testach "
                 "jedno p < 0,05 wychodzi przypadkiem). p-value odpowiada na wąskie pytanie o "
                 "zgodność danych z hipotezą zerową — nie na pytanie „czy metoda działa”."
             ),
             expect="""p to prawdopodobieństwo danych przy założeniu hipotezy zerowej, nie prawdopodobieństwo hipotezy; potrzebna wielkość efektu i korekta na liczne testy.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: nie mówi, nie mowi, nie znaczy, nie jest prawdopodobieństwem, nie jest prawdopodobienstwem, nie jest to prawdopodobieństwo, nie na pytanie, błędn, bledn, odwraca, myln, nie jest szansą, nie jest szansa, wiarygodn.""")
]


def fill() -> None:
    register(_T)
