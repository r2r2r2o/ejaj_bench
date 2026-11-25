"""Historyczny wynik nie jest porównywalny z wynikiem dla zmienionego promptu."""
import json
from pathlib import Path

def test_changed_prompt_does_not_count_as_score_repair():
    data=json.loads((Path(__file__).parent.parent/'docs/audyty/replay-zalaczonych.json').read_text())
    rows=[row for row in data['cases'] if row['status']=='scored']
    f1=next(row for row in rows if row['finding']=='F0001')
    assert f1['prompt_changed'] and f1['same_counted'] is None
    assert all(row['same_counted'] is None for row in rows if row.get('prompt_changed') is not False)
    assert all(row['same_counted'] in (True,False) for row in rows if row.get('prompt_changed') is False)
    assert any('prompt_changed' not in row and row['same_counted'] is None for row in rows)
