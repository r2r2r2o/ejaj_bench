# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=en-u-cohesion-devices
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
"""en-u-cohesion-devices — English: cohesion between paragraphs (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics


# Techniki spójności. Liczą się tylko w zdaniu z czasownikiem zalecenia lub opisu,
# bez zaprzeczenia, więc lista samych haseł nie wystarcza.
_DEVICES = {
    'łączniki': r'lacznik|spojnik|wyrazen\w* przejsciow|przejsc\w*|transition|connector|linking word|discourse marker'
                r'|\bhowever\b|\btherefore\b|\bmoreover\b|\bfurthermore\b|as a result|consequently|in addition'
                r'|\bdlatego\b|w zwiazku z tym|\bzatem\b|\bponadto\b|w rezultacie',
    'odesłania': r'zaim\w*|odwol\w*|nawiaz\w*|referencj\w*|odniesieni\w*|\bthis\s+\w+|\bthese\b|\bsuch\b|\brefer\w*'
                 r'|pronoun',
    'zdanie tematu i przejście treści': r'zdani\w* (?:tematyczn|tematu|wprowadzaj|otwieraj|zamykaj|przejsciow)\w*'
                 r'|topic sentence|\brema\b|rheme|given.new|znane.{1,3}nowe|zapowi\w*|pomost\w*|\bbridg\w*'
                 r'|leads? into|prowadz\w* (?:do|ku) (?:analiz|rekomendac|nastep)',
    'spójność leksykalna': r'powtorz\w*|powtarza\w*|kluczow\w* (?:termin|slow|pojec)\w*|key terms?|synonim\w*'
                 r'|parafraz\w*|leksykaln\w*|lexical|repeat\w*',
}
_VERB = (r'\b(?:uzy\w*|stosuj\w*|zastosuj|zaczyn\w*|zacznij|konc\w*|zakoncz\w*|polacz\w*|lacz\w*|odwol\w*'
         r'|nawiaz\w*|powtorz\w*|powtarza\w*|wprowadz\w*|pokaz\w*|sygnaliz\w*|buduj\w*|dodaj\w*|pomaga\w*'
         r'|sluz\w*|zapewni\w*|tworz\w*|wskazuj\w*|pozwala\w*|otworz\w*|otwier\w*|zamyk\w*|prowadz\w*'
         r'|zapowi\w*|use|start|begin|end|link|refer|repeat|signal|help\w*|connect|open|close|lead\w*|show)\b')
_REJECT_DEVICE = (r'\bnie (?:uzywaj|stosuj|lacz|odwoluj|nawiazuj|powtarzaj)\w*|\bbez (?:lacznik|zaimk|odwolan)'
                  r'|niezalezn\w*|\bdon.?t use|\bdo not use')
# Błędy spójności. Liczą się tylko w zdaniu, które mówi o unikaniu lub błędzie.
_AVOID = (r'\bunik\w*|\bnie (?:naduzywaj|zaczynaj|uzywaj|stosuj|powtarzaj|mieszaj|wprowadzaj|dodawaj|zostawiaj'
          r'|przeskakuj|zmieniaj)\w*|\bbled\w*|\bblad\w*|avoid|don.?t|do not|never|mistake|pitfall|pulapk\w*')
_ERRORS = {
    'nadmiar łączników': r'naduzyw\w*|zbyt (?:wiele|duzo|czest)\w*|nadmiar\w*|tym samym (?:lacznik|spojnik|slow)\w*'
                         r'|kazd\w* (?:akapit|zdani)\w* (?:od|tym samym)|overus\w*|too many|mechaniczn\w*'
                         r'|same (?:connector|word|transition)',
    'niepasujący łącznik': r'(?:niepasuj|niewlasciw|bledn|nieadekwatn|nietrafn|niezgodn)\w* [^.;\n]{0,30}'
                           r'(?:lacznik|spojnik|connector|transition)|mismatch\w*|wrong connector'
                           r'|(?:however|jednak)[^.;\n]{0,50}(?:bez|nie ma|no|without|where there is no)[^.;\n]{0,15}'
                           r'(?:kontrast|contrast|przeciwstaw)',
    'niejasne odesłanie': r'niejasn\w* (?:zaim|odwol|odnies|referenc)\w*|bez rzeczownika|without a noun'
                          r'|vague (?:this|reference|pronoun)|ambiguous|dwuznaczn\w*|wieloznaczn\w*'
                          r'|(?:zaim\w*|odwol\w*|odniesieni\w*|this)[^.;\n]{0,40}(?:niejasn|nie wiadomo)',
    'brak przejścia': r'nagl\w* (?:przejsc|zmian|skok)\w*|skok\w* (?:myslow|tematu)|abrupt\w*|brak\w* (?:przejsc|polacz|zwiazk)\w*'
                      r'|brak\w*\s+(?:\w+\s+)?(?:przejsc|polacz|zwiazk)\w*|bez przejsc\w*',
    'nowa treść w rekomendacji': r'now\w* (?:informacj|dan|argument|dowod|fakt)\w*[^.;\n]{0,40}rekomendac\w*'
                                 r'|new (?:evidence|information|data|arguments?)'
                                 r'|rekomendac\w*[^.;\n]{0,40}(?:nie wynika|oderwan|niezwiazan|bez zwiazku)'
                                 r'|recommendation[^.;\n]{0,30}(?:doesn.?t|does not) follow',
    'monotonia': r'(?:powtarzan|powtorzen)\w* (?:tych samych|tego samego|w kolko)|repetitive|monoton\w*',
    'mieszanie ról akapitów': r'miesz\w* [^.;\n]{0,40}(?:funkcj|rol|tresc|akapit|watk|temat)\w*|analiz\w* w rekomendac\w*|mixing',
}


def _clauses(text: str) -> list[tuple[str, bool]]:
    """Zdania z informacją, czy stoją w sekcji o błędach (pod nagłówkiem „Błędy do unikania:”)."""
    body = fold_diacritics(presentation_text(text)).casefold()
    clauses, in_errors = [], False
    for line in body.split('\n'):
        heading = line.strip().rstrip('*').strip()
        if heading.endswith(':') and len(re.findall(r'\w+', heading)) <= 6:
            in_errors = bool(re.search(_AVOID, heading))
            continue
        for part in re.split(r'[;!?]|\.(?=\s|$)|,\s*(?=(?:ale|lecz|jednak|but)\b)', line):
            if part.strip():
                clauses.append((part.strip(), in_errors))
    return clauses


def _cohesion(text: str, _ref: str = '') -> tuple[float, str]:
    """Dwie niezależne części pytania: jak połączyć akapity i jakich błędów unikać.

    Połączenie wymaga co najmniej dwóch różnych technik spójności, każdej w zdaniu
    z zaleceniem; część o błędach wymaga co najmniej jednego konkretnego błędu
    wskazanego jako coś do unikania.
    """
    devices, errors = set(), set()
    for clause, in_errors in _clauses(text):
        if in_errors or re.search(_AVOID, clause):
            errors.update(name for name, rx in _ERRORS.items() if re.search(rx, clause))
        elif re.search(_VERB, clause) and not re.search(_REJECT_DEVICE, clause):
            devices.update(name for name, rx in _DEVICES.items() if re.search(rx, clause))
    ok_devices, ok_errors = len(devices) >= 2, bool(errors)
    return (ok_devices + ok_errors) / 2, (f'techniki: {sorted(devices) or "brak"} | '
                                          f'błędy: {sorted(errors) or "brak"}')


_T: list[Task] = [
    Task(key="en-u-cohesion-devices", domain="angielski", level=6, tags=["statyczna"],
             title="English: cohesion between paragraphs (ultra hard)",
             prompt=(
                 "Masz trzy akapity: problem, analiza, rekomendacja. Jak połączyć je spójnie "
                 "i jakich błędów unikać?"
             ),
             max_tokens=700,
             evaluator=_cohesion,
             solution=(
                 "Spójność buduje się warstwami: CONNECTORS między zdaniami i akapitami "
                 "(`however`, `therefore`, `moreover`, `furthermore`), które pokazują LOGICZNY "
                 "ZWIĄZEK, oraz REFERENCJA zaimkowa (`this`, `these`, `such`) odsyłająca do "
                 "pojęcia z poprzedniego akapitu. Każdy akapit powinien mieć ZDANIE TEMATU "
                 "(topic sentence), a przejścia opierać na TEMACIE i REMACIE — koniec jednego "
                 "akapitu zapowiada początek następnego. Pomaga też SPÓJNOŚĆ LEKSYKALNA "
                 "(powtórzenia kluczowych terminów i SYNONIMY/parafraza). Błąd: nie zaczynaj "
                 "każdego akapitu tym samym łącznikiem i nie nadużywaj ich — nadmiar przesadza "
                 "i zaciera treść."
             ),
             expect="""Connectors + referencja zaimkowa + topic sentence + spójność leksykalna; nie przesadzać.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: logicz, logiczn, związek, zwiazek, zależnoś, zaleznosc.""")
]


def fill() -> None:
    register(_T)
