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
             difficulty=4,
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
             expect='Interpolacja ${...} (także w heredocu) jest widoczna dla grafu; depends_on tylko gdy identyfikator jest literałem albo spoza konfiguracji.')
]


def fill() -> None:
    register(_T)
