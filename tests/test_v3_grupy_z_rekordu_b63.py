"""B63: grupa zadania w porównaniu bierze się z ZAPISANEGO rekordu.

Bieżący rejestr jest jedynie fallbackiem dla rekordów bez deklaracji
`capability_group`. Deklaracje niezgodne / nieznane nie wracają po cichu
do rejestru. Ogół (ranking/Δ) nie zmienia się — wykluczenie dotyczy tylko
porównań grupowych.
"""
import localbench.v3.reporter as module


def _model(name, tasks):
    return {"name": name, "quality": {"tasks": tasks}}


def _rec(key, score, group=None):
    rec = {"key": key, "level": 2, "score": score}
    if group is not None:
        rec["capability_group"] = group
    return rec


def _doc(a_tasks, b_tasks):
    return {"models": [_model("A", a_tasks), _model("B", b_tasks)]}


def test_deklaracja_rekordu_wygrywa_z_biezacym_rejestrem(monkeypatch):
    # Rejestr "twierdzi" logika_rozumowanie, rekordy deklarują matematyka_statystyka.
    import types
    monkeypatch.setattr(module, "get_task",
                        lambda key: types.SimpleNamespace(domain="logika"))
    a = [_rec(f"k-{i}", 0.9 if i % 2 else 0.5, "matematyka_statystyka") for i in range(4)]
    b = [_rec(f"k-{i}", 0.3, "matematyka_statystyka") for i in range(4)]
    out = module.ComparisonReporter().aggregate(_doc(a, b))
    assert out["dostepne"]
    assert [g["grupa"] for g in out["grupy"]] == ["matematyka_statystyka"]
    assert out["grupy_pochodzenie"]["deklaracja"] == 4
    assert out["grupy_pochodzenie"]["rejestr"] == 0
    assert "zapisanych rekordów" in out["ostrzezenie_pochodzenia_grup"]
    assert "bieżące" not in out["ostrzezenie_pochodzenia_grup"].lower()


def test_sprzeczne_deklaracje_wyjmuja_pare_z_grup_bez_zmiany_ogolu(monkeypatch):
    import types
    monkeypatch.setattr(module, "get_task",
                        lambda key: types.SimpleNamespace(domain="logika"))
    a = [_rec("k-1", 0.9, "matematyka_statystyka"), _rec("k-2", 0.8, "kod_python_dane")]
    b = [_rec("k-1", 0.2, "kod_python_dane"), _rec("k-2", 0.4, "kod_python_dane")]
    out = module.ComparisonReporter().aggregate(_doc(a, b))
    assert out["dostepne"]
    assert out["grupy_pochodzenie"]["sprzeczne_deklaracje"] == 1
    assert out["sprzeczne_deklaracje_grup"] == 1
    grupy = {g["grupa"]: g["n"] for g in out["grupy"]}
    assert grupy == {"kod_python_dane": 1}  # k-1 wyjęta (sprzeczne deklaracje)
    # Ogół wciąż uwzględnia obie pary — ranking/Δ nietknięty.
    assert out["ogolem"]["n"] == 2


def test_jednostronna_deklaracja_uzyta_i_policzona(monkeypatch):
    import types
    monkeypatch.setattr(module, "get_task",
                        lambda key: types.SimpleNamespace(domain="logika"))
    a = [_rec("k-1", 0.9, "matematyka_statystyka"), _rec("k-2", 0.7)]
    b = [_rec("k-1", 0.3), _rec("k-2", 0.2)]
    out = module.ComparisonReporter().aggregate(_doc(a, b))
    assert out["grupy_pochodzenie"]["deklaracja_jednostronna"] == 1
    assert out["grupy_pochodzenie"]["rejestr"] == 1
    grupy = {g["grupa"]: g["n"] for g in out["grupy"]}
    assert grupy.get("matematyka_statystyka") == 1
    assert grupy.get("logika_rozumowanie") == 1


def test_nieznana_deklaracja_nie_wraca_po_cichu_do_rejestru(monkeypatch):
    import types
    monkeypatch.setattr(module, "get_task",
                        lambda key: types.SimpleNamespace(domain="logika"))
    a = [_rec(f"k-{i}", 0.5, "grupa_z_innego_wydania") for i in range(3)]
    b = [_rec(f"k-{i}", 0.5, "grupa_z_innego_wydania") for i in range(3)]
    out = module.ComparisonReporter().aggregate(_doc(a, b))
    assert out["grupy_pochodzenie"]["nieznana_deklaracja"] == 3
    assert out["grupy_pochodzenie"]["rejestr"] == 0
    g = next(g for g in out["grupy"] if g["grupa"] == "nieznana")
    assert g["n"] == 3 and g["publishable"] is False


def test_rekordy_bez_deklaracji_zachowuja_stare_zachowanie(monkeypatch):
    import types
    monkeypatch.setattr(module, "get_task",
                        lambda key: types.SimpleNamespace(domain="logika"))
    a = [_rec(f"k-{i}", 0.5) for i in range(3)]
    b = [_rec(f"k-{i}", 0.5) for i in range(3)]
    out = module.ComparisonReporter().aggregate(_doc(a, b))
    assert out["grupy_pochodzenie"]["rejestr"] == 3
    assert "bieżące" in out["ostrzezenie_pochodzenia_grup"].lower()
    assert "historycz" in out["ostrzezenie_pochodzenia_grup"].lower()
    assert [g["grupa"] for g in out["grupy"]] == ["logika_rozumowanie"]


def test_pusty_string_jako_deklaracja_to_brak(monkeypatch):
    import types
    monkeypatch.setattr(module, "get_task",
                        lambda key: types.SimpleNamespace(domain="logika"))
    a = [_rec("k-1", 0.5, "")]
    b = [_rec("k-1", 0.5, "   ")]
    out = module.ComparisonReporter().aggregate(_doc(a, b))
    assert out["grupy_pochodzenie"]["rejestr"] == 1
