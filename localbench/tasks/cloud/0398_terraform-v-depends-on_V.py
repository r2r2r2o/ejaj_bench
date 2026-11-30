# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=terraform-v-depends-on
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=infra_chmura_devops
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
"""terraform-v-depends-on — Terraform: zależność, której nie widać (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re
from localbench.static_eval import must_have

def _depends_on_widzi_interpolacje(base):
    import re
    from localbench.util import fold_diacritics
    _interp = re.compile(r'interpolac\w*|heredoc', re.I)
    _ukrycie = re.compile(r'ukrywa\s+(?:te\s+)?zaleznosci?|zaleznosc\s+znika', re.I)

    def _ev(text, reference=''):
        score, detail = base(text, reference)
        body = fold_diacritics(text or '')
        if _interp.search(body):
            for m in _ukrycie.finditer(body):
                before = body[max(0, m.start() - 25):m.start()]
                after = body[m.end():m.end() + 10]
                if re.search(r'\bnie\s*$', before):
                    continue
                if re.search(r'literal\w*,?\s*$', before):
                    continue
                if re.match(r'\s*dopiero', after):
                    continue
                return min(score, 0.5), 'rozpoznano błędną tezę: ' + detail
        return score, detail
    _ev.requires = base.requires
    return _ev

_T: list[Task] = [
    Task(key='terraform-v-depends-on', domain='terraform',
             level=5,
             tags=[],
             title='Terraform: zależność, której nie widać (V)',
             # F0399: premisa 'odwołanie schowane w szablonie' myliła interpolację
             # z ukryciem — interpolacja ${...} (także w heredocu) JEST widoczna
             # dla grafu. Ukrywa dopiero literał albo wartość spoza konfiguracji.
             prompt='Zasób korzysta z identyfikatora utworzonego przez inny zasób, ale identyfikator jest WKLĘJONY DO SZABLONU JAKO LITERAŁ (zwykły tekst, nie interpolacja ${...}). Raz działa, raz nie. Jak wymusić kolejność i czym to się różni?',
             max_tokens=950,
             evaluator=_depends_on_widzi_interpolacje(must_have([
                 ['depends_on'],
                 ['niejawn', 'implicit', 'wynika z grafu', 'graf zależności', 'widzi zależność'],
                 ['jawn', 'explicit', 'wymusz'],
                 ['poczekaj na ten zasób', 'deklaracja', 'bez przekazywania wartości'],
                 ['nie ukrywa', 'niczego nie ukrywa', 'jest widoczna', 'widoczna dla',
                  'widoczne dla', 'widzi interpolacj'],
                 ['literał', 'literal', 'jako literał', 'spoza konfiguracji', 'wklejony jako',
                  'zwykły tekst', 'zwykly tekst'],
             ])),
             solution='Interpolacja `${zasób.atrybut}` — także w heredocu — jest ODNIESIENIEM i Terraform widzi zależność NIEJAWNĄ: kolejność wynika z grafu, a szablon tekstowy sam w sobie niczego nie ukrywa. Zależność znika dopiero, gdy identyfikator jest WKLĘJONY JAKO LITERAŁ albo pochodzi spoza konfiguracji — wtedy (i tylko wtedy) kolejność wymusza JAWNE `depends_on`. Różnica: niejawna jest precyzyjniejsza i sama się aktualizuje, jawna to deklaracja „poczekaj na ten zasób”, bez przekazywania wartości. Zasada: najpierw zamień literał na BEZPOŚREDNIE odwołanie, `depends_on` traktuj jako ostateczność (i pamiętaj, że nie leczy opóźnień propagacji w chmurze).',
             expect="""Interpolacja ${...} (także w heredocu) jest widoczna dla grafu; depends_on tylko gdy identyfikator jest literałem albo spoza konfiguracji.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: niejawn, implicit, wynika z grafu, graf zależności, widzi zależność, jawn, explicit, wymusz, poczekaj na ten zasób, deklaracja, bez przekazywania wartości.""")
]


def fill() -> None:
    register(_T)
