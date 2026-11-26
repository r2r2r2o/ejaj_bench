"""test_2238_f0541_deployment_is_1 — wyodrębnione z tests/test_shard10_f0541_deployment.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("wcf-v-binding-dobor")


NEG = (
    "Zasięg to decyzja wdrożeniowa: transport (binding, protokół, kanał, "
    "tcp/http) + sieć (siec, port, zapora, firewall, adres, dostęp). TCP jest "
    "routowalny; intranet-only to konfiguracja, nie protokół — nie mylić "
    "z potokiem nazwanym. Naprawa: autoryzowany przegląd, zewnętrznie wspierany "
    "protokół za zgodą, bezpieczeństwo (szyfrowanie, uwierzytelnienie, tls, "
    "certyfikat), klient zgodny — ewentualnie proxy/brama/pośrednik."
)


def test_f0541_deployment_is_1():
    assert _evaluate(TASK, NEG)[0] == 1.0

