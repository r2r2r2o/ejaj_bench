"""test_1847_angle_valid_distinction — wyodrębnione z tests/test_shard09_f0456_heading_position.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_angle_valid_distinction():
    valid = ('Dwunastokąt foremny, 12 boków; suma skrętów 360°, pełny obrót; żółw wraca '
             'do punktu startu, kontur zamknięty; skręt 30° to kąt zewnętrzny. Sama suma '
             '360 gwarantuje tylko powrót kierunku — domknięcie pozycji wymaga równych '
             'boków, przy jednym dłuższym boku figura by się nie zamknęła.')
    assert _evaluate(get_task('logo-h-kat-zewnetrzny'), valid)[0] == 1.0

