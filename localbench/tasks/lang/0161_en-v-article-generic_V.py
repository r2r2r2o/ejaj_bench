# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=en-v-article-generic
# verifier_kind=consistency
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
"""en-v-article-generic — English: generic reference and articles (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have
from localbench.tasks._internal.meaning_guards import wrap as meaning_guard

_T: list[Task] = [
    Task(key="en-v-article-generic", domain="angielski", level=5,
             title="English: generic reference and articles (very hard)",
             prompt=(
                 "Three sentences with the same noun:\n"
                 "(1) „Lions are dangerous.” (2) „The lion is dangerous.” "
                 "(3) „A lion is dangerous.”\n"
                 "All three can talk about the whole kind rather than one animal. "
                 "Name the construction used in each and explain how meaning and naturalness "
                 "can depend on the predicate and context."
             ),
             max_tokens=650,
             evaluator=meaning_guard(must_have([
                 ["generic reference", "generyczn", "odniesieni ogóln", "odniesieni ogoln"],
                 ["zero article", "brak przedimka", "bez przedimka"],
                 ["definite article", "określon", "okreslon"],
                 ["indefinite article", "nieokreślon", "nieokreslon"],
                 ["species", "gatunek", "class", "klasa"],
             ]), 'generic'),
             solution=(
                 "All three can express GENERIC reference. (1) Bare plural with ZERO ARTICLE "
                 "often makes a general statement about members of a CLASS or SPECIES. "
                 "(2) A DEFINITE ARTICLE with a singular noun can refer to a kind. "
                 "(3) An INDEFINITE ARTICLE with a singular noun can make a characterizing "
                 "generalization about an arbitrary member, not just a definition. "
                 "The choice depends on CONTEXT and predicate: the forms have different "
                 "restrictions, so there is no universally applicable naturalness ranking."),
             expect="All three are generic reference: bare plural with ZERO ARTICLE (species/class), DEFINITE ARTICLE singular — kind reference, INDEFINITE ARTICLE singular — characterizing generalization; context and predicate matter.")
]


def fill() -> None:
    register(_T)
