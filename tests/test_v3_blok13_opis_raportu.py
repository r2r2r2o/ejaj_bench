"""Tekstowe ograniczenia raportu bez modelu, sieci i zmiany rankingu."""
from localbench.report import winner, write_markdown
from localbench.scoring import summarize


def _model(name, values, aborted):
    records = [{"key": f"t{i}", "domain": "matematyka", "title": f"T{i}",
                "level": 1, "score": score, "detail": "OK", "error": False}
               for i, score in enumerate(values)]
    q = summarize(records, aborted=aborted, planned=10)
    q["tasks"] = records
    if aborted:
        q["aborted_tasks"] = aborted
        q["aborted_keys"] = [f"t{i}" for i in range(len(values), 10)]
    return {"name": name, "quality": q, "swe": {}, "speed": {}}


def test_raport_nie_obiecuje_powtarzalnosci_lub_pelnego_zapisu(tmp_path):
    doc = {"meta": {"settings": {"temperature": 0.7, "seed": None}},
           "models": [_model("m", [1.0], 9)]}
    path = tmp_path / "report.md"
    write_markdown(doc, str(path))
    text = path.read_text(encoding="utf-8")
    assert "temperature = 0.7, seed = None" in text
    assert "nie gwarantują powtarzalności" in text
    assert "mogą być ucięte" in text
    assert "pełny audyt, także rozumowanie" not in text
    assert "porównywalność nie wynika" in text


def test_fallback_winner_pozostaje_wybor_wyniku_czesciowego(tmp_path):
    short, longer = _model("krotki", [1.0], 9), _model("dluzszy", [0.8] * 8, 2)
    assert winner([short, longer], "quality")["name"] == "krotki"
    path = tmp_path / "report.md"
    write_markdown({"meta": {}, "models": [short, longer]}, str(path))
    text = path.read_text(encoding="utf-8")
    assert "Wskazanie opisowe jakości ogólnej" in text
    assert "obejmuje również wyniki częściowe lub o nieznanym pokryciu" in text
    assert "porównywalność nie wynika" in text
    assert short["quality"]["pct"] == 100.0 and longer["quality"]["pct"] == 80.0


def test_opis_anulowan_zachowuje_historyczny_format_bez_polityki_resume(tmp_path):
    doc = {'meta': {}, 'models': [_model('legacy', [1.0], 9)]}
    path = tmp_path / 'legacy.md'
    write_markdown(doc, str(path))
    text = path.read_text(encoding='utf-8')
    assert '**Przerwano przed wysłaniem:** `legacy`' in text
    assert '**Historyczne pola przerwania:**' not in text


def test_resume_raport_historyczne_anulowania_bez_kluczy(tmp_path):
    item = _model('m', [1.0], 9)
    item['quality'].pop('aborted_keys')
    item['quality']['coverage_policy'] = {'version': 'declared-plan-v1'}
    path = tmp_path / 'report.md'
    write_markdown({'meta': {}, 'models': [item]}, str(path))
    line = next(x for x in path.read_text().splitlines() if '**Historyczne pola przerwania:**' in x)
    assert 'zapisano licznik **9**; przykładowe klucze: brak.' in line
    assert ' i 9 więcej' not in line
    assert 'nie ustalają liczby niewysłanych zadań po scaleniu' in line
