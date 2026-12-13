# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=en-u-hedging-academic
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""en-u-hedging-academic — English: hedging in academic writing (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.tasks._internal.meaning_guards import wrap as meaning_guard
from localbench.util import fold_diacritics

_SENTENCE = re.compile(r'[^.!?\n]+')
_TOPIC = (re.compile(r'\bsocial\s+(?:media|networks?|networking|platforms?)\b'), re.compile(r'\bdemocra\w*'))
_HEDGE = re.compile(r'\b(?:may|might|could|can|suggest\w*|indicat\w*|appear\w*|seem\w*|likely|possibl\w*|'
                    r'potential\w*|tend\w*|arguabl\w*|argued|associated\s+with|linked\s+to|correlat\w*)\b')
_CATEGORICAL = re.compile(r'\b(?:prov\w*|destroy\w*|clearly|undeniabl\w*|certainly|definitely|undoubtedly|'
                          r'without\s+(?:a\s+)?doubt|it\s+is\s+(?:a\s+)?fact)\b')
_ORIGINAL = re.compile(r'this\s+proves\s+that\s+social\s+media\s+destroys\s+democracy')
_SWAP = r'(?:→|->|=>|zamiast|instead\s+of|in\s+place\s+of|replac\w*|zastap\w*|zastapi\w*|zamien\w*|zmieni\w*|' \
        r'soften\w*|zlagodzi\w*|oslabi\w*|na\s+["„“”]?)'
# „zamiast (kategorycznego) proves użyto suggests” — słowo zastępowane przed nowym.
_INSTEAD = r'\b(?:zamiast|instead\s+of|in\s+place\s+of)\s+(?:\w+\s+){0,2}["„“”]?'
_TECHNIQUES = (
    ('modalność / hedging', re.compile(
        r'\b(?:czasownik\w*\s+modaln\w*|modal\w*|hedg\w*|asekur\w*|tryb\w*\s+przypuszczaj\w*|tentative)\b')),
    ('słabsze orzeczenie zamiast proves', re.compile(
        rf'\bprov\w*\b[^.\n]{{0,50}}?{_SWAP}[^.\n]{{0,40}}?\b(?:suggest\w*|indicat\w*|show\w*|point\w*|impl\w*|'
        rf'sugeruj\w*|wskazuj\w*|slabsz\w*)'
        rf'|\b(?:suggest\w*|indicat\w*|points?\s+to|implies)\b[^.\n]{{0,40}}?\b(?:zamiast|instead\s+of|in\s+place\s+of)'
        rf'\s+["„“”]?prov\w*|\bslabsz\w*\s+(?:orzeczen\w*|czasownik\w*|verb\w*)|\b(?:weaker|reporting)\s+verb'
        rf'|{_INSTEAD}prov\w*\b[^.\n]{{0,40}}?\b(?:suggest\w*|indicat\w*|show\w*|point\w*|impl\w*)')),
    ('złagodzenie destroys', re.compile(
        rf'\bdestroy\w*\b[^.\n]{{0,50}}?{_SWAP}[^.\n]{{0,40}}?\b(?:contribut\w*|undermin\w*|erod\w*|erosion|associated|'
        rf'weaken\w*|harm\w*|affect\w*|influenc\w*|threat\w*|zwiaz\w*|wplyw\w*)'
        rf'|\b(?:contribut\w*|undermin\w*|erod\w*|erosion|associated\s+with|weaken\w*|harm\w*|affect\w*)\b'
        rf'[^.\n]{{0,50}}?\b(?:zamiast|instead\s+of|in\s+place\s+of)\s+["„“”]?destroy\w*'
        rf'|\bzwiaz\w*\s+(?:zamiast|a\s+nie)\s+(?:przyczyn\w*|skutk\w*)'
        rf'|{_INSTEAD}destroy\w*\b[^.\n]{{0,40}}?\b(?:contribut\w*|undermin\w*|erod\w*|erosion|associated|'
        rf'weaken\w*|harm\w*|affect\w*|influenc\w*)')),
    ('ograniczenie zakresu', re.compile(
        r'\bogranicz\w*\s+(?:\w+\s+)?(?:zakres\w*|uogolnien\w*|twierdzen\w*|tez\w*)|\bzakres\w*|\bscope\b|'
        r'\bin\s+(?:some|certain)\s+(?:contexts?|cases|countries)\b[^.\n]{0,40}?(?:ogranicz|zaw\w*|limit\w*)')),
    ('odwołanie do dowodów', re.compile(
        r'\b(?:odwol\w*|odniesien\w*|odnies\w*|powol\w*|attribut\w*|cit\w*|zrodl\w*|oparci\w*|opier\w*|'
        r'opart\w*)\b[^.\n]{0,40}?'
        r'\b(?:badan\w*|dan\w*|dowod\w*|evidence|research|findings|literatur\w*|studies)')),
)
_NEGATED = re.compile(r'\b(?:nie|not|no)\s+(?:\w+\s+){0,2}$')


def _academic_sentence(body: str) -> bool:
    for m in _SENTENCE.finditer(body):
        sentence = m.group(0)
        if _ORIGINAL.search(sentence) or not all(p.search(sentence) for p in _TOPIC):
            continue
        if _HEDGE.search(sentence) and not _CATEGORICAL.search(sentence):
            return True
    return False


def _hedged_rewrite(text: str, _ref: str = '') -> tuple[float, str]:
    """0,5: złagodzona wersja zdania o social media i demokracji; 0,5: co najmniej dwa nazwane zabiegi."""
    # Kursywa `*proves*` zostaje po presentation_text; gwiazdka nie niesie treści.
    body = fold_diacritics(presentation_text(text)).casefold().replace('*', '')
    rewrite = 0.5 if _academic_sentence(body) else 0.0
    named = [name for name, pattern in _TECHNIQUES
             if any(not _NEGATED.search(body[max(0, m.start() - 16):m.start()]) for m in pattern.finditer(body))]
    explanation = 0.5 if len(named) >= 2 else 0.0
    return rewrite + explanation, (f'wersja akademicka: {"ok" if rewrite else "brak"} | '
                                   f'zabiegi: {", ".join(named) or "brak"}')

_T: list[Task] = [
    Task(key="en-u-hedging-academic", domain="angielski", level=6, tags=["statyczna"],
             title="English: hedging in academic writing (ultra hard)",
             prompt=(
                 "Zamień zdanie „This proves that social media destroys democracy” na wersję "
                 "akademicką i wyjaśnij, jakie zabiegi zastosowałeś."
             ),
             max_tokens=700,
             evaluator=meaning_guard(_hedged_rewrite, 'hedge'),
             solution=(
                 "Wersja: „The available EVIDENCE suggests that social media may CONTRIBUTE TO the "
                 "erosion of democratic norms in SOME contexts.” Zastosowane zabiegi: HEDGING — "
                 "czasowniki modalne (`may`, `might`) i słabsze orzeczenia (`suggests`, "
                 "`indicates`) zamiast `proves`; `proves` jest ZBYT KATEGORYCZNY, bo badania "
                 "zwykle nie DOWODZĄ przyczynowości, tylko ją sugerują. Zamiast „destroys” — "
                 "`may contribute to` osłabia pewność, ale zachowuje sugestię częściowej "
                 "przyczynowości; `is associated with` opisuje związek bez twierdzenia o przyczynie. "
                 "Ograniczenie zakresu (`in some contexts`, `not all`, `tendency`) i odniesienie "
                 "do BADAŃ/`findings` zamiast gołej tezy."
             ),
             expect="""Hedging: suggests/may, ograniczenie zakresu; may contribute to sugeruje przyczynowość, is associated with wskazuje związek.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: proves, dowodzi, nie do udowodnienia, zbyt kategoryczn, absolutn, evidence, findings, badania, dane wskazuj, literatura.""")
]


def fill() -> None:
    register(_T)
