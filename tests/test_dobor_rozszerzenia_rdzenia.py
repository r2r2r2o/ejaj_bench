"""Reguły doboru partii rozszerzenia core-v1 na syntetycznej puli (bez `results/`)."""

import sys

from tools import dobor_rozszerzenia_rdzenia as dobor
from tools.dobor_rozszerzenia_rdzenia import (BLISKIE_DUPLIKATY, kolejka, kwota, podzial_wykonania, ranking,
                                              sha, warunek, wybierz)


def _wiersz(key: str, domain: str, kind: str = "text") -> dict:
    return {"key": key, "domain": domain, "kind": kind, "level": 1}


def _po_sha(klucze: list[str]) -> list[str]:
    return sorted(klucze, key=sha)


def test_ranking_follows_first_batch_quotas_with_list_order_for_ties() -> None:
    assert ranking("Struktury") == ["json", "csv", "yaml", "xml"]
    assert ranking("Liczby") == ["matematyka", "prawdopodobienstwo", "statystyka", "macierze"]


def test_execution_split_keeps_seven_to_three_with_half_up() -> None:
    assert podzial_wykonania(2) == (("code", 1), ("sql", 1))
    assert podzial_wykonania(3) == (("code", 2), ("sql", 1))
    assert podzial_wykonania(5) == (("code", 4), ("sql", 1))
    assert podzial_wykonania(10) == (("code", 7), ("sql", 3))


def test_quota_takes_lowest_hashes_and_skips_excluded_keys() -> None:
    pula = [_wiersz(f"json-{i}", "json") for i in range(6)]
    kolejne = _po_sha([w["key"] for w in pula])
    assert kwota(pula, warunek("json"), 2, set()) == kolejne[:2]
    assert kwota(pula, warunek("json"), 2, {kolejne[0]}) == kolejne[1:3]


def test_near_duplicate_is_replaced_in_place_by_the_next_key() -> None:
    duplikat = next(iter(BLISKIE_DUPLIKATY))
    inne = [f"instr-{i}" for i in range(30)]
    pula = [_wiersz(k, "instrukcje") for k in [duplikat, *inne]]
    kolejne = _po_sha([duplikat, *inne])
    pozycja = kolejne.index(duplikat)
    assert pozycja < len(kolejne) - 1, "dobierz inne klucze: duplikat nie może być ostatni"
    ile = pozycja + 1
    # Duplikat zajmuje ostatnie miejsce kwoty; trafia tam pierwszy klucz spoza niej.
    assert kwota(pula, warunek("instrukcje"), ile, set()) == kolejne[:pozycja] + [kolejne[ile]]


def test_text_groups_ignore_executable_tasks() -> None:
    pula = [_wiersz("json-code", "json", "code"), _wiersz("json-text", "json")]
    assert kwota(pula, warunek("json"), 2, set()) == ["json-text"]


def test_exhausted_domain_passes_its_place_to_the_next_ranked_domain() -> None:
    pula = [_wiersz("j1", "json"), _wiersz("y1", "yaml"), _wiersz("x1", "xml"),
            _wiersz(next(k for k in BLISKIE_DUPLIKATY if k.startswith("csv")), "csv")]
    assert wybierz(pula, set(), 3)["Struktury"] == ["j1", "y1", "x1"]


def test_more_cards_than_domains_cycles_through_the_ranking() -> None:
    pula = [_wiersz(f"{d}{i}", d) for d in ("logika", "wnioskowanie", "rozumowanie") for i in range(2)]
    wybor = wybierz(pula, set(), 5)["Logika"][:5]  # szósty to uzupełnienie po pustych grupach
    assert [k.rstrip("01") for k in wybor] == ["logika", "wnioskowanie", "rozumowanie", "logika", "wnioskowanie"]


def test_queue_rotates_groups_and_keeps_order_inside_a_group() -> None:
    wybor = {"Liczby": ["l1", "l2"], "Logika": ["g1", "g2"], "Język": ["j1", "j2"],
             "Struktury": ["s1", "s2"], "Wykonanie": ["c1", "q1"]}
    assert [k for _, k in kolejka(wybor)] == ["l1", "g1", "j1", "s1", "c1", "l2", "g2", "j2", "s2", "q1"]


def test_missing_sql_slot_is_filled_with_the_next_code_key() -> None:
    kod = [_wiersz(f"kod-{i}", "kod", "code") for i in range(6)]
    pula = [*kod, _wiersz("sql-0", "sqlite", "sql")]
    kolejne = _po_sha([w["key"] for w in kod])
    # [:5]: dalsze klucze to uzupełnienie po pustych grupach tekstowych
    assert wybierz(pula, set(), 5)["Wykonanie"][:5] == kolejne[:4] + ["sql-0"]
    assert wybierz(pula[:-1], set(), 5)["Wykonanie"][:5] == kolejne[:5]


def test_places_of_exhausted_groups_pass_one_by_one_to_groups_with_stock() -> None:
    domeny = {"Liczby": "matematyka", "Logika": "logika", "Język": "polski", "Struktury": "json"}
    pula = [_wiersz(f"{d}-{i}", d) for d in domeny.values() for i in range(4)]
    pula = [w for w in pula if w["key"] not in {"json-2", "json-3"}]
    pula += [_wiersz("kod-0", "kod", "code")]
    wybor = wybierz(pula, set(), 2)
    # Brakuje 1 miejsca w Wykonaniu (brak sql i drugiego code): dostaje je Liczby.
    assert [len(wybor[g]) for g in ("Liczby", "Logika", "Język", "Struktury", "Wykonanie")] == [3, 2, 2, 2, 1]
    assert wybor["Liczby"] == _po_sha([f"matematyka-{i}" for i in range(4)])[:3]
    # Gdy Struktury też są krótkie, kolejne miejsce bierze następna grupa z zapasem.
    wybor = wybierz(pula, set(), 3)
    assert [len(wybor[g]) for g in ("Liczby", "Logika", "Język", "Struktury", "Wykonanie")] == [4, 4, 4, 2, 1]


def test_rule_two_uses_new_domains_in_the_same_groups() -> None:
    assert ranking("Liczby", 2) == ["fizyka", "wektory", "probabilistyka"]
    assert ranking("Struktury", 2) == ["logo", "regex", "dane"]
    pula = [_wiersz(f"{d}-{i}", d) for d in ("fizyka", "wektory", "matematyka") for i in range(3)]
    wybor = wybierz(pula, set(), 2, 2)["Liczby"][:2]
    assert [k.split("-")[0] for k in wybor] == ["fizyka", "wektory"]
    # reguła 1 dla tej samej puli bierze tylko starą dziedzinę
    assert {k.split("-")[0] for k in wybierz(pula, set(), 2)["Liczby"]} == {"matematyka"}


def test_rule_two_execution_takes_code_from_any_domain_and_no_other_kinds() -> None:
    kod = [_wiersz(f"py-{i}", "python", "code") for i in range(3)] + [_wiersz("mac-0", "macierze", "code")]
    pula = [*kod, _wiersz("c-0", "c", "c"), _wiersz("sql-0", "sqlite", "sql"), _wiersz("dane-0", "dane")]
    wybor = wybierz(pula, set(), 3, 2)
    assert wybor["Wykonanie"][:3] == _po_sha([w["key"] for w in kod])[:3]
    assert "c-0" not in sum(wybor.values(), []) and "sql-0" not in sum(wybor.values(), [])
    assert wybor["Struktury"][0] == "dane-0"


def test_rule_three_takes_second_level_domains_only_after_the_first_level_is_exhausted() -> None:
    assert ranking("Liczby", 3) == ["fizyka", "wektory", "probabilistyka", "kryptografia", "ml"]
    pula = ([_wiersz(f"fizyka-{i}", "fizyka") for i in range(2)] + [_wiersz("wektory-0", "wektory")]
            + [_wiersz(f"{d}-{i}", d) for d in ("kryptografia", "ml") for i in range(3)])
    wybor = wybierz(pula, set(), 6, 3)["Liczby"][:6]
    assert [k.split("-")[0] for k in wybor] == ["fizyka", "wektory", "fizyka", "kryptografia", "ml", "kryptografia"]
    # reguła 2 dla tej samej puli kończy się na pierwszym poziomie
    assert len(wybierz(pula, set(), 6, 2)["Liczby"]) == 3


def test_rule_four_preserves_both_earlier_levels_before_taking_new_domains() -> None:
    pula = [_wiersz(d, d) for d in ("wektory", "ml", "olap", "powerbi")]
    assert wybierz(pula, set(), 4, 3)["Liczby"] == ["wektory", "ml"]
    assert wybierz(pula, set(), 4, 4)["Liczby"] == ["wektory", "ml", "olap", "powerbi"]


def test_rule_five_adds_fourth_level_only_where_groups_ran_short() -> None:
    assert ranking("Liczby", 5)[-3:] == ["gcp", "azure", "aws"]
    assert ranking("Język", 5) == ranking("Język", 4)
    pula = [_wiersz(d, d) for d in ("olap", "gcp", "azure")]
    assert wybierz(pula, set(), 3, 4)["Liczby"] == ["olap"]
    assert wybierz(pula, set(), 3, 5)["Liczby"] == ["olap", "gcp", "azure"]


def test_rule_six_adds_fifth_level_for_every_group_after_the_fourth() -> None:
    assert ranking("Liczby", 6)[-3:] == ["narzedzia", "msbuild", "nuget"]
    assert ranking("Język", 6)[-2:] == ["bash", "powershell"]
    assert ranking("Liczby", 6)[:-3] == ranking("Liczby", 5)
    pula = [_wiersz(d, d) for d in ("aws", "narzedzia", "msbuild")]
    assert wybierz(pula, set(), 3, 5)["Liczby"] == ["aws"]
    assert wybierz(pula, set(), 3, 6)["Liczby"] == ["aws", "narzedzia", "msbuild"]


def test_rule_seven_takes_every_code_kind_but_no_text_or_sql() -> None:
    rodzaje = ("code", "c", "cpp", "cs", "ts", "tf", "json")
    pula = [_wiersz(f"{r}-0", "dowolna", r) for r in rodzaje]
    pula += [_wiersz("sql-0", "sqlite", "sql"), _wiersz("java-0", "java", "java"), _wiersz("t-0", "dowolna")]
    assert wybierz(pula, set(), 2, 7)["Wykonanie"] == _po_sha([f"{r}-0" for r in rodzaje])
    assert wybierz(pula, set(), 2, 6)["Wykonanie"] == ["code-0"]


def test_rule_eleven_takes_first_rule_domains_before_later_levels() -> None:
    assert ranking("Liczby", 11) == ranking("Liczby", 1) + ranking("Liczby", 10)
    pula = [_wiersz(d, d) for d in ("aws", "statystyka", "matematyka")]
    assert wybierz(pula, set(), 3, 11)["Liczby"] == ["matematyka", "statystyka", "aws"]
    assert wybierz(pula, set(), 3, 10)["Liczby"] == ["aws"]


def test_restored_task_goes_first_in_its_group_from_rule_eleven() -> None:
    przywrocone = "azure-h-prywatny-punkt"
    assert przywrocone not in BLISKIE_DUPLIKATY
    klucze = [przywrocone, *(f"azure-{i}" for i in range(20))]
    pula = [_wiersz(k, "azure") for k in klucze]
    assert _po_sha(klucze)[0] != przywrocone, "dobierz inne klucze: przywrócone nie może być pierwsze wg SHA"
    pula.append(_wiersz("mat-0", "matematyka"))
    assert wybierz(pula, set(), 2, 11)["Liczby"][:2] == [przywrocone, "mat-0"]
    assert wybierz(pula, set(), 2, 10)["Liczby"][:2] == _po_sha(klucze)[:2]


def test_replay_keeps_sources_and_excludes_previous_cards_and_pilot(tmp_path, monkeypatch, capsys) -> None:
    old_source = tmp_path / "old-bench.json", tmp_path / "old-runspec.json"
    new_source = tmp_path / "new-bench.json", tmp_path / "new-runspec.json"
    for path in (*old_source, *new_source):
        path.touch()

    old_row = _wiersz("stare", "fizyka")
    new_row = _wiersz("nowe", "wektory")
    pilot_row = _wiersz("pilot", "fizyka")
    pools = {old_source: [old_row], new_source: [old_row, pilot_row, new_row]}
    core_manifest = tmp_path / "core.json"
    core_manifest.write_text('{"kandydaci": [{"klucz": "pilot"}]}', encoding="utf-8")
    docs = {"old.md": [(1, "Liczby", "stare")], "new.md": [(2, "Liczby", "nowe")]}
    loaded = []

    def read_pool(*source):
        loaded.append(source)
        return pools[source]

    monkeypatch.setattr(dobor, "WYNIKI", old_source[0])
    monkeypatch.setattr(dobor, "RUNSPEC", old_source[1])
    monkeypatch.setattr(dobor, "LISTA_RDZENIA", core_manifest)
    monkeypatch.setattr(dobor, "PARTIE", (("old.md", 1, 6), ("new.md", 1, 6)))
    monkeypatch.setattr(dobor, "ZRODLA_PARTII", {"new.md": new_source})
    monkeypatch.setattr(dobor, "pula_z_przebiegu", read_pool)
    monkeypatch.setattr(dobor, "karty_dokumentu", docs.__getitem__)
    monkeypatch.setattr(sys, "argv", ["dobor", "--sprawdz"])

    assert dobor.main() == 0
    assert loaded == [old_source, new_source]
    output = capsys.readouterr().out
    assert "old.md: zgodna" in output
    assert "new.md: zgodna" in output
