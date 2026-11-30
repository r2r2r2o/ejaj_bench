# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pl-h-strona-bierna-podmiot
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=jezyk_instrukcje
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
"""pl-h-strona-bierna-podmiot — Polski: podmiot w stronie biernej (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='pl-h-strona-bierna-podmiot', domain='polski', level=4, tags=["edge"],
             title='Polski: podmiot w stronie biernej (H)',
             prompt='W zdaniu „Został wybrany na przewodniczącego” wskaż podmiot i wyjaśnij, kto wykonuje czynność. Dlaczego zdanie nie mówi tego wprost?',
             max_tokens=900,
             evaluator=must_have([
                 ['końcówka', 'końcówki', 'osoba, o której mowa', 'forma domyślna'],
                 ['stron', 'biern'],
                 ['nie mówi', 'nie wskazuje', 'pomija', 'wykonawc'],
                 ['brak', 'nie ma', 'nie podano', 'anonimow'],
             ]),
             solution='Podmiotem jest osoba, o której mowa — w formie DOMYŚLNEJ, bo końcówka „został” wskazuje rodzaj męski, ale samego rzeczownika w zdaniu nie ma. Zdanie jest w STRONIE BIERNEJ: czynność (wybranie) jest przedstawiona z punktu widzenia tego, kogo dotyczy, a WYKONAWCA — czyli kto wybierał (zarząd, walne zgromadzenie) — jest POMINIĘTY. To najważniejsza funkcja strony biernej w tekstach urzędowych: pozwala mówić o skutku bez wskazania odpowiedzialnego. Dlatego w analizie zdań trzeba rozróżnić podmiot (kto został wybrany) od wykonawcy (kto wybierał) — w stronie biernej to NIE TA SAMA osoba, a przy braku dopełnienia wykonawczego („przez kogo”) wykonawcy po prostu BRAK.',
             expect="""Podmiot domyślny (on — ten, kogo wybrano); zdanie w stronie biernej pomija WYKONAWCĘ, więc nie wiadomo, kto wybierał.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: końcówka, końcówki, osoba, o której mowa, forma domyślna, brak, nie ma, nie podano, anonimow.""")
]


def fill() -> None:
    register(_T)
