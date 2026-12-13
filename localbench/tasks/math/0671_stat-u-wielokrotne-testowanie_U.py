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

import re

from localbench.answer_fields import presentation_text, scalar
from localbench.tasks import Task, register
from localbench.util import fold_diacritics


_NUM = r'(\d{1,4}(?:[.,]\d{1,4})?|jedn\w*|dw\w*|zero|pol\b)'
_WORDS = {'jedn': 1, 'dw': 2, 'zero': 0, 'pol': 0.5}
_EXPECT = r'oczekiw\w*|oczeku\w*|spodziew\w*|przecietn\w*|srednio|wartosc\w* oczekiwan\w*|\be\s*\[|expected'
_STANCE = (r'nieuzasadnion\w*|przedwczesn\w*|pochopn\w*|\bnie (?:jest |sa )?(?:uzasadnion|wiarygodn|przekonuj)\w*'
           r'|\bnie mozna\b[^.;\n]{0,30}(?:oglos|uznac|twierdzic|wnioskowac|traktowac)\w*'
           r'|\bnie (?:sa|stanowia)\b[^.;\n]{0,15}dowod\w*'
           r'|\bmoga byc\b[^.;\n]{0,25}(?:przypadkow|falszyw|dzielem przypadku)\w*|zgodn\w* z (?:przypadkiem|oczekiwan)\w*'
           r'|w granicach przypadku|\bnie swiadcz\w*|(?:potrzebn|koniecz|wymagan)\w* (?:jest )?korekt\w*|wymaga\w* korekt\w*'
           r'|(?:nalezy|trzeba)\s+(?:\w+\s+){0,2}(?:skorygowac|zastosowac korekt|uwzglednic|poprawic)\w*'
           r'|przypadk\w*[^.;\n]{0,20}(?:wyjasni|tlumacz)\w*|niewiele wiecej niz|tyle,? ile (?:daje )?przypad')
_REASON = (r'wielokrotn\w*|wiel\w* (?:testow|hipotez|porownan)|\b20 (?:testow|hipotez)|dwudziest\w*|dwadziesc\w*|korekt\w*'
           r'|bonferron\w*|\bholm\w*|\bfdr\b|benjamin\w*|rodzin\w*|liczb\w* testow|replik\w*|potwierdz\w*'
           r'|oczekiw\w*|oczeku\w*|przypadk\w*')
_ENDORSE = re.compile(r'\b(?:jest|sa)\s+(?:w pelni\s+)?(?:uzasadnion|sluszn|wiarygodn|realn|potwierdzon|prawdziw)\w*')
_CONDITION = r'niezalezn\w*|zakladaj\w*|przy zalozeniu|gdyby|jesli|jezeli|o ile|tylko przy|wymaga\w*|zalezn\w*'


def _value(raw: str) -> float | None:
    for stem, value in _WORDS.items():
        if raw.startswith(stem):
            return value
    number = scalar(raw)
    return None if number is None else float(number)


def _expected_counts(clauses: list[str]) -> list[float | None]:
    """Wartość z każdego zdania o wartości oczekiwanej: po ostatnim „=”, po „:”/„wynosi”
    albo bezpośrednio po czasowniku („oczekujemy jednego…”)."""
    values = []
    for clause in clauses:
        if not re.search(_EXPECT, clause):
            continue
        if '=' in clause:
            match = re.match(r'\s*' + _NUM, clause.rsplit('=', 1)[1])
        else:
            match = (re.search(r'(?::|\bwynosi|\bto|\bokolo|\bok\.)\s*' + _NUM, clause)
                     or re.search(r'(?:' + _EXPECT + r')\s+(?:sie\s+)?(?:okolo\s+)?' + _NUM, clause))
        if match:
            values.append(_value(match[1]))
    return values


def _multiple_testing(text: str, _ref: str = '') -> tuple[float, str]:
    """Dwie części: ocena ogłoszenia i oczekiwana liczba fałszywych trafień.

    Liczba: każda deklaracja wartości oczekiwanej musi dawać 1 (20 × 0,05).
    Ocena: ogłoszenie jest nieuzasadnione, z powodem (wielokrotne testowanie,
    korekta, porównanie z przypadkiem). Uznanie zależności za potwierdzone albo
    bezwarunkowe „64%” (testy na tych samych danych nie są niezależne) zeruje ocenę.
    """
    body = fold_diacritics(presentation_text(text)).casefold()
    clauses = [c for c in re.split(r'[;\n!?]|\.(?=\s|$)', body) if c.strip()]
    counts = _expected_counts(clauses)
    count_ok = bool(counts) and all(value == 1 for value in counts)
    endorse = any(not re.search(r'\b(?:nie|czy|jesli|jezeli|gdyby)\b', body[max(0, m.start() - 25):m.start()])
                  for m in _ENDORSE.finditer(body))
    unconditional = False
    for i, clause in enumerate(clauses):
        if re.search(r'\b64\s*%|\b0\{?[,.]\}?64\b|\b64 procent', clause):
            following = clauses[i + 1] if i + 1 < len(clauses) else ''
            qualifier = re.match(r'\W*(?:o ile|przy zalozeniu|zakladajac|jesli|jezeli|tylko|ale|jednak|wymaga|to zalozenie)', following)
            context = ' '.join([clauses[i - 1] if i else '', clause, following if qualifier else ''])
            unconditional |= not re.search(_CONDITION, context)
    verdict = any(re.search(_STANCE, c) and re.search(_REASON, c) for c in clauses)
    assessment = verdict and not endorse and not unconditional
    return (count_ok + assessment) / 2, (f'liczba={counts} | ocena={"ok" if assessment else "NIE"}'
                                         f'{" (uznanie wyników)" if endorse else ""}'
                                         f'{" (bezwarunkowe 64%)" if unconditional else ""}')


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
             # F0447: E[V] = 1 działa zawsze (liniowość); 64% wymaga niezależnych odrzuceń.
             evaluator=_multiple_testing,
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
