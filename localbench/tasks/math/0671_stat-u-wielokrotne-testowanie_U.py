# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=stat-u-wielokrotne-testowanie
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
"""stat-u-wielokrotne-testowanie — Statystyka: 20 testów i dwa „istotne” wyniki (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="stat-u-wielokrotne-testowanie", domain="statystyka",
             level=6,
             title="Statystyka: 20 testów i dwa „istotne” wyniki (U)",
             prompt=(
                 "Zespół sprawdził 20 hipotez na tych samych danych przy poziomie istotności "
                 "0,05 i dostał dwa wyniki „istotne statystycznie”. Ogłoszono dwie ważne "
                 "zależności. Oceń to i policz, ile fałszywych trafień można oczekiwać przy "
                 "braku jakiegokolwiek efektu."
             ),
             max_tokens=1050,
             # F0447: E[V] = 1 działa ZAWSZE (liniowość), ale 64% = 1 − 0,95²⁰ wymaga
             # NIEZALEŻNYCH odrzuceń — na tych samych danych jest nieuzasadnione.
             # Bezwarunkowe „64%” (samo prawdopodobieństwo) nie dostaje już grupy 5.
             evaluator=must_have([
                 ["1", "jedno", "jednego", "jedną", "jedna",
                  "20 × 0,05", "20 * 0,05", "20·0,05"],
                 ["0,05", "5%", "pięć procent"],
                 ["korekt", "bonferroni", "holm", "fdr", "benjamini", "fałszyw", "falszyw",
                  "rodzin", "rodziny", "wielokrotn", "wielokrotnego", "liczba testów", "liczby testów"],
                 ["liniowoś", "liniowos", "suma prawdopodobieństw", "suma prawdopodobienstw",
                  "suma wartości oczekiwanych", "suma wartosci oczekiwanych",
                  "bez względu na", "bez wzgledu na", "nie wymaga",
                  "przy dowolnej", "nawet przy zależnych", "nawet przy zaleznych",
                  "też gdy zależne", "tez gdy zalezne", "zawsze wynosi 1", "zawsze 1"],
                 ["niezależn", "niezalezn", "przy założeniu", "przy zalozeniu",
                  "gdyby", "zakładając", "zakladajac", "warunki", "union bound",
                  "nierówność Boole", "nierownosc Boole", "nie wyznacza", "nie wynika",
                  "górne oszacowanie", "gorne oszacowanie", "ostrożnie", "ostroznie",
                  "zależne", "zalezne"],
             ]),
             solution=(
                 "Przy BRAKU jakiegokolwiek prawdziwego efektu każde z 20 testów ma 5% szans na "
                 "wynik „istotny” z czystego przypadku, więc OCZEKIWANA liczba fałszywych "
                 "trafień to 20 × 0,05 = 1 — z LINIOWOŚCI wartości oczekiwanej (suma "
                 "prawdopodobieństw), więc to 1 działa przy dowolnej zależności, także na tych "
                 "samych danych. Natomiast szansa na co najmniej jedno fałszywe trafienie "
                 "1 − 0,95²⁰ ≈ 0,64, czyli 64%, zachodzi TYLKO PRZY NIEZALEŻNYCH odrzuceniach; "
                 "na wspólnych danych odrzucenia są zależne i dokładne ryzyko rodzinne jest "
                 "nieznane (identyczne odrzucenia dałyby 5%, a nierówność Boole'a daje tylko "
                 "trywialne ograniczenie górne). "
                 "Dlatego dwa wyniki na dwadzieścia nie są dowodem dwóch zależności. Rozwiązanie: "
                 "KOREKTA na WIELOKROTNE testowanie — Bonferroni dzieli próg przez liczbę "
                 "testów (0,05 / 20 = 0,0025), HOLM robi to stopniowo i jest mniej konserwatywny, "
                 "FDR (Benjamini–Hochberg) kontroluje odsetek FAŁSZYWYCH odkryć i sprawdza się "
                 "przy wielu testach. KOREKTA musi objąć CAŁĄ RODZINĘ testów, czyli wszystkie "
                 "hipotezy sprawdzane na tym samym zbiorze — nie tylko te, które opisano w "
                 "raporcie. Dodatkowo: wyniki „istotne” trzeba zgłaszać wszystkie, nie tylko "
                 "udane, bo inaczej mamy publikowanie wybranych. Praktyczny wniosek: przy "
                 "eksploracji wielu hipotez wynik pojedynczy jest wskazówką do POTWIERDZENIA na "
                 "nowych danych, a nie odkryciem."
             ),
             expect="Oczekiwane 1 fałszywe trafienie (20 × 0,05, z liniowości — przy dowolnej "
                    "zależności); 64% szans na jakiekolwiek tylko przy niezależnych odrzuceniach; "
                    "potrzebna korekta (Bonferroni/Holm/FDR) dla całej rodziny testów.")
]


def fill() -> None:
    register(_T)
