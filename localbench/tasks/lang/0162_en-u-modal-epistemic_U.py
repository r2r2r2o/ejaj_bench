# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=en-u-modal-epistemic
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
"""en-u-modal-epistemic — English: epistemic vs deontic modality (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="en-u-modal-epistemic", domain="angielski", level=6,
             title="English: epistemic vs deontic modality (ultra hard)",
             prompt=(
                 "Trzy zdania używają tego samego czasownika modalnego:\n"
                 "(1) „You ___ have left the door open.” (2) „You ___ leave the door "
                 "open.” (3) „You ___ be tired.” (w każde luki wstaw „must”)\n"
                 "a) Zaklasyfikuj każde odczytanie, używając standardowego dwudzielnego "
                 "podziału w semantyce modalności.\n"
                 "b) Zdanie (3) ma dwa możliwe odczytania. Jakie i dlaczego?\n"
                 "c) Zdanie (1) mówi o przeszłości. Która część konstrukcji ją wyraża?\n"
                 "d) Dlaczego „You must have must left” jest niegramatyczne?"
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["epistemic", "epistemiczn", "wnioskowani", "dedukcj"],
                 ["deontic", "deontyczn", "obowiąz", "obowiaz", "zobowiązani", "zobowiazani"],
                 ["dwuznaczn", "wieloznaczn", "ambiguous", "dwie interpretacj"],
                 ["had to", "przeszł", "przeszl", "past"],
                 ["modal", "modał", "modaln"],
                 ["bezokolicznik", "perfect infinitive", "have +", "nie można dwóch",
                  "nie mozna dwoch", "drugi modal"],
             ]),
             solution=(
                 'a) (1) i (3) są EPISTEMIC (wnioskowanie: „musiałeś zostawić”, '
                 '„musisz być zmęczony” = na pewno jesteś). (2) jest DEONTIC (obowiązek).\n'
                 'b) Zdanie (3) jest dwuznaczne: epistemic (wnioskuję to) albo deontic '
                 '(masz obowiązek być zmęczony — dziwne, ale możliwe jako polecenie).\n'
                 'c) Przeszłość odczytania epistemicznego to „must have left” — '
                 'perfect infinitive (bezokolicznik przeszły), nie forma przeszła modala.\n'
                 'd) Modal nie może być poprzedzony drugim modalem — dlatego nie można '
                 'postawić dwóch kopii, a przeszłość realizuje bezokolicznik „have left”.'
             ),
             expect="""Epistemic (1)(3), deontic (2); (3) dwuznaczne; przeszłość = perfect infinitive.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: modal, modał, modaln.""")
]


def fill() -> None:
    register(_T)
