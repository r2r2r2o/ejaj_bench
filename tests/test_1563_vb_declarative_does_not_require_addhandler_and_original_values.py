"""test_1563_vb_declarative_does_not_require_addhandler_and_original_values — wyodrębnione z tests/test_shard08_reference_semantics.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_vb_declarative_does_not_require_addhandler_and_original_values():
 vb='Pole WithEvents btn, metoda Handles btn.Click. W C# odpowiednik btn.Click += Handler; AddHandler jest opcjonalny.'
 assert _evaluate(get_task('vb-procedury-zdarzenia'),vb.replace(' AddHandler jest opcjonalny.',''))[0]==1
 orm='Porównaj pierwotną wartość pola w warunku WHERE przy aktualizacji. Zero wierszy to konflikt, odśwież dane i pozwól scalić.'
 assert _evaluate(get_task('orm-u-wspolbieznosc-optymistyczna'),orm)[0]==1

