"""MERGE / RESUME helpers (#88, P2) — czysta logika scalania.

Wydzielone z `cli.py` DOSŁOWNIE, bez zmiany zachowania: tożsamość modelu przy
scalaniu, reguła „pomiary nigdy się nie mieszają", odświeżenie wersji zestawu,
zakres czasu i warunki w `meta`, lista warstw wpisu.

`cli.py` zachowuje te same nazwy jako aliasy, więc `monkeypatch.setattr(cli,
"_odswiez_wersje_zestawu", ...)` w testach #86/#87 nadal działa: `cmd_resume`
i `cmd_merge` wołają nazwy ze swojego globals, nie z tego modułu.
"""
from __future__ import annotations

import json
import os


def _klucz_modelu(entry: dict) -> tuple:
    """Tożsamość modelu przy scalaniu: nazwa + adres serwera.

    Sama `name` nie wystarcza: dwa różne serwery mogą wystawić model o tej samej
    nazwie (np. `bielik` na porcie 8080 i na 8081) — to NIE jest ten sam model
    i nie wolno ich scalić. Gdy `config` nie ma, zostaje sama nazwa.
    """
    base = ((entry.get("config") or {}).get("base_url")) or ""
    return (str(entry.get("name") or "").strip().lower(), str(base).strip().rstrip("/").lower())


def _scal_wpisy(merged: list[dict], wpisy: list[dict]) -> tuple[int, int]:
    """Dokłada wpisy do listy, łącząc te same modele z różnych przebiegów.

    Reguła: **pomiary nigdy się nie mieszają**. Warstwa, którą wpis już ma, zostaje
    nietknięta — nawet jeśli nowy plik ma dla niej inny wynik. Scalenie dwóch
    różnych pomiarów tej samej warstwy dałoby liczbę, której nie zmierzył żaden
    przebieg. Uzupełniane są tylko warstwy PUSTE, czyli dokładnie ten przypadek,
    dla którego `merge` istnieje: osobno puszczona wydajność, osobno jakość.

    Zwraca (liczba nowych wpisów, liczba uzupełnionych warstw).
    """
    indeks = {_klucz_modelu(m): m for m in merged}
    nowych = 0
    uzupelnionych = 0
    for wpis in wpisy:
        klucz = _klucz_modelu(wpis)
        cel = indeks.get(klucz)
        if cel is None:
            indeks[klucz] = wpis
            merged.append(wpis)
            nowych += 1
            continue
        for warstwa in ("speed", "quality", "swe"):
            if not cel.get(warstwa) and wpis.get(warstwa):
                cel[warstwa] = wpis[warstwa]
                uzupelnionych += 1
        # `errors` z przebiegu, w którym warstwa padła, przestaje być aktualne,
        # gdy inny przebieg tę warstwę policzył. Bez tego werdykt pokazywałby
        # „BŁĄD" mimo kompletu danych.
        if not cel.get("errors") and wpis.get("errors"):
            cel["errors"] = list(wpis["errors"])
        for pole in ("config", "timings", "source", "path", "quant", "file"):
            if not cel.get(pole) and wpis.get(pole):
                cel[pole] = wpis[pole]
    return nowych, uzupelnionych


def _odswiez_wersje_zestawu(dokument: dict, pliki: list[str]) -> None:
    """Wpisz do `meta` AKTUALNĄ wersję zestawu i oznacz rozjazd wobec źródeł.

    Scalenie (`resume`) i łączenie (`merge`) biorą `meta` z pliku bazowego.
    Bez odświeżenia wynik twierdzi, że zmierzono go zestawem, którego już nie ma —
    a to najgorszy rodzaj cichej nieprawdy, bo wygląda na poprawną metadaną.
    """
    import json as _json

    try:
        from .tasks_version import compute_manifest, oznacz_rozjazd
    except Exception:
        return

    meta = dokument.setdefault("meta", {})
    try:
        manifest = compute_manifest()
    except Exception as exc:          # wersjonowanie nie może wywalić scalania
        meta["tasks_version_error"] = f"{type(exc).__name__}: {exc}"[:200]
        return

    meta.update({
        "tasks_count": manifest["task_count"],
        "tasks_content_hash": manifest["content_hash"],
        "tasks_rubric_hash": manifest["rubric_hash"],
        "tasks_set_hash": manifest["set_hash"],
        "tasks_set_label": manifest["set_label"],
    })

    # Rozjazd liczony wobec KAŻDEGO źródła — scalenie plików z różnych wydań
    # zestawu jest czasem konieczne, ale musi być widoczne w wyniku.
    rozjazdy = {}
    for sciezka in pliki:
        try:
            with open(sciezka, encoding="utf-8") as fh:
                d = _json.load(fh)
        except Exception:
            continue
        r = oznacz_rozjazd(d, manifest)
        if r.get("zmienil_sie"):
            rozjazdy[os.path.basename(sciezka)] = r.get("powod") or "inny zestaw"
    if rozjazdy:
        meta["tasks_drift"] = rozjazdy


def _scal_metadane(wszystkie: list[dict], pierwsza: dict) -> dict:
    """Scala `meta` z wielu plików: zakres czasu zamiast daty z pliku #1.

    Reguła: `started` = najwcześniejszy, `finished` = najpóźniejszy. Przy jednym
    pliku wynik jest identyczny jak wcześniej (kompatybilność). `host` i `settings`
    NIE są uśredniane ani podmieniane — jeśli pliki się różnią, wstawiamy jawne
    ostrzeżenie, bo uśredniona temperatura albo „wolniejsza maszyna” byłyby
    liczbami, których nikt nie zmierzył.

    (#10) `sandbox_status` jest scalany TAK SAMO uczciwie: jeden wspólny status
    zostaje, różne warunki izolacji dają jawny wpis `divergent`, a pliki sprzed
    #10 dają `unknown`. NIGDY nie podstawiamy statusu bieżącej maszyny pod
    cudze pomiary — to byłaby liczba, której nikt nie zmierzył.
    """
    meta = dict(pierwsza)
    starty = [m.get("started") for m in wszystkie if isinstance(m.get("started"), str)]
    konce = [m.get("finished") for m in wszystkie if isinstance(m.get("finished"), str)]
    if starty:
        meta["started"] = min(starty)
    if konce:
        meta["finished"] = max(konce)
    if len(wszystkie) > 1:
        def _warianty(pole):
            wart = [json.dumps(m.get(pole), sort_keys=True, ensure_ascii=False)
                    for m in wszystkie if m.get(pole) is not None]
            return sorted(set(wart))

        hosty = _warianty("host")
        ustawienia = _warianty("settings")
        if len(hosty) > 1:
            meta["host"] = {"platform": "różne maszyny w scalonych plikach"}
            meta["host_variants"] = len(hosty)
        if len(ustawienia) > 1:
            meta["settings_variants"] = len(ustawienia)
            # zostawiamy ustawienia z pliku #1, ale raport ma o tym powiedzieć
            meta["settings_note"] = (f"scalono {len(ustawienia)} różne zestawy ustawień "
                                     f"(temperatura/seed mogą się różnić między plikami)")
    from .sandbox_stamp import scal_statusy
    meta["sandbox_status"] = scal_statusy(wszystkie)
    return meta


def _entry_layers(entry: dict) -> list[str]:
    return [
        layer
        for layer, key in (("speed", "speed"), ("quality", "quality"), ("swe", "swe"))
        if entry.get(key)
    ]



# ============================================================================
# (#89, P1) FAIL-CLOSED tożsamość przebiegów przy `merge`
# ----------------------------------------------------------------------------
# Ocena zewnętrzna: „Preserve source provenance; do not infer it from display
# strings or current registry state" oraz „strict comparison on the same
# assessed task set". #86 zrobił `resume` fail-closed. `merge` nadal łączył
# DOWOLNE pliki quality i produkował tabelę porównawczą, w której 61,5% z
# planu A stało obok 40,0% z planu B — bez jednej linii ostrzeżenia o
# tożsamości. Różnica `settings`/`host` była tylko `settings_variants: 2`.
#
# Reguła: `merge` wolno łączyć WARSTWY (speed + quality + swe). Nie wolno mu
# porównywać dwóch pomiarów jakości, co do których nie udowodniono, że mają
# ten sam plan, gradera, schemat i ustawienia. Gdy dowodu nie ma — odmawiamy,
# a nie zgadujemy po nazwie modelu czy aktualnym rejestrze zadań.
# ============================================================================

class MergeIdentityError(ValueError):
    """`merge` nie może udowodnić, że pliki mierzą to samo. rc=2, bez raportu."""


def _kanoniczny(obj) -> str:
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, default=str)


def tozsamosc_pliku(sciezka: str, dokument: dict) -> dict:
    """Wyciąga DOWODY tożsamości z jednego pliku, niczego nie odtwarzając.

    UWAGA: `speed` i `swe` nie mają RunSpecu (#86 dotyczy warstwy quality),
    więc plik bez `quality` jest NEUTRALNY — może dołożyć wydajność do
    zweryfikowanego pomiaru jakości bez odmowy.
    """
    meta = dokument.get("meta") if isinstance(dokument.get("meta"), dict) else {}
    wpisy = [m for m in (dokument.get("models") or []) if isinstance(m, dict)]
    jakosci = [m["quality"] for m in wpisy if isinstance(m.get("quality"), dict)]

    ids: set[str] = set()
    gradery: set[str] = set()
    schematy: set[int] = set()
    plany: set[str] = set()
    plan_set: str | None = None
    modele: dict[tuple, set[str]] = {}
    for m in wpisy:
        q = m.get("quality")
        if not isinstance(q, dict):
            continue
        sid = q.get("run_spec_id")
        if sid:
            ids.add(str(sid))
            modele.setdefault(_klucz_modelu(m), set()).add(str(sid))
        ref = q.get("run_spec_ref") if isinstance(q.get("run_spec_ref"), dict) else {}
        if ref.get("grader_version"):
            gradery.add(str(ref["grader_version"]))
        if isinstance(q.get("schema_version"), int):
            schematy.add(q["schema_version"])
        if isinstance(q.get("planned_keys"), list):
            plany.add(_kanoniczny(q["planned_keys"]))
        # pkt 2: identyczność ZESTAWU UŻYTEGO, nie całego katalogu. Bierzemy ją
        # z referencji RunSpec; plik bez referencji (schema 2) zostaje z `None`,
        # a gate traktuje to jako brak dowodu, nie jako zgodność.
        if plan_set is None:
            for zrodlo in (ref.get("plan_set_hash"), q.get("plan_set_hash")):
                if isinstance(zrodlo, str) and zrodlo.strip():
                    plan_set = zrodlo
                    break
    for sid in (meta.get("run_spec_ids") or []):
        if isinstance(sid, str) and sid:
            ids.add(sid)
    for ref in (meta.get("run_specs") or []):
        if isinstance(ref, dict):
            if ref.get("grader_version"):
                gradery.add(str(ref["grader_version"]))
            if isinstance(ref.get("schema_version"), int):
                schematy.add(ref["schema_version"])
            if ref.get("run_spec_id"):
                ids.add(str(ref["run_spec_id"]))
    if isinstance(meta.get("schema_version"), int):
        schematy.add(meta["schema_version"])

    h = (meta.get("tasks_set_hash"), meta.get("tasks_content_hash"),
         meta.get("tasks_rubric_hash"))
    skroty = _kanoniczny(list(h)) if any(h) else None
    ust = meta.get("settings")
    ustawienia = _kanoniczny([meta.get("settings_schema"), ust]) if isinstance(ust, dict) else None
    # (#10) Wspólny mianownik: `status_id` piaskownicy (jądro/izolacja/tryb).
    # `None` dla plików sprzed #10 → traktowane NEUTRALNIE (kompatybilność).
    from .sandbox_stamp import status_id
    sandbox_status_id = status_id(meta)

    if not jakosci:
        status = "neutral"
    elif all(q.get("run_spec_id") for q in jakosci):
        status = "identified"
    elif not any(q.get("run_spec_id") for q in jakosci):
        status = "legacy"
    else:
        status = "partial"

    return {
        "path": sciezka,
        "name": os.path.basename(sciezka),
        "status": status,
        "has_quality": bool(jakosci),
        "ids": ids,
        "gradery": gradery,
        "schematy": schematy,
        "plany": plany,
        "plan_set": plan_set,
        "skroty": skroty,
        "ustawienia": ustawienia,
        "sandbox_status_id": sandbox_status_id,
        "modele": modele,
    }


def sprawdz_tozsamosc_merge(dokumenty: list[tuple[str, dict]] | None = None, *,
                            migawki: list[dict] | None = None,
                            allow_legacy: bool = False,
                            allow_mixed: bool = False) -> dict:
    """Weryfikuje, czy wolno zestawić pomiary JAKOŚCI w jednym raporcie.

    `dokumenty` to lista `(ścieżka, wczytany JSON)`. Rzuca
    `MergeIdentityError` przy pierwszej grupie naruszeń — komunikat zawsze
    wymienia pliki i podaje jawny przełącznik zgody. Zwraca skrót, który
    trafia do `meta.merge_identity` wynikowego pliku.
    """
    # `migawki` pozwala zrobić zdjęcie tożsamości W MOMENCIE WCZYTANIA pliku.
    # To konieczne: `_scal_wpisy()` dokłada brakujące warstwy do wpisu z
    # pierwszego pliku, MUTUJĄC wczytany dokument. Gdyby gate czytał dokumenty
    # po scaleniu, plik `speed` wyglądałby na drugi pomiar `quality` i odmawiał
    # prawidłowego połączenia warstw (wykryte kontrprzykładem #89).
    pliki = (list(migawki) if migawki is not None
             else [tozsamosc_pliku(p, d) for p, d in (dokumenty or [])])
    jakosciowe = [f for f in pliki if f["has_quality"]]
    naruszenia: list[tuple[str, str]] = []       # (opis, nazwa_flaga)
    # POCHODZENIE rejestru różni się, ale zestaw użyty w planie jest ten sam.
    # To informacja dla człowieka, nie powód odmowy — patrz niżej.
    pochodzenie_rozbiezne = False

    for f in pliki:
        if f["status"] == "partial":
            naruszenia.append((
                f"{f['name']}: część wpisów `quality` ma RunSpec, część nie — "
                "plik jest wewnętrznie sprzeczny", "allow_legacy"))

    statusy = {f["status"] for f in jakosciowe}
    if len(jakosciowe) >= 2:
        nazwy = ", ".join(f["name"] for f in jakosciowe)
        # (#10) WSPÓLNY MIANOWNIK: dwa pomiary jakości z różną piaskownicą
        # (inne jądro / izolacja hosta / tryb wykonania) NIE mogą trafić do
        # jednej tabeli porównawczej bez jawnej zgody `--allow-mixed`.
        # `None` (plik sprzed #10) jest pomijany — kompatybilność wsteczna.
        # `.get()` odporne też na migawki zbudowane ręcznie w testach.
        sbx = [f.get("sandbox_status_id") for f in jakosciowe
               if f.get("sandbox_status_id")]
        if len(set(sbx)) > 1:
            naruszenia.append((
                f"różny status piaskownicy ({', '.join(sorted(set(sbx)))}) — "
                f"przebiegi z różnych maszyn / warunków izolacji: {nazwy}",
                "allow_mixed"))
        if "identified" in statusy and "legacy" in statusy:
            naruszenia.append((
                f"mieszanie zweryfikowanego przebiegu (RunSpec) z historycznym "
                f"plikiem bez RunSpecu: {nazwy}", "allow_legacy"))
        elif statusy == {"legacy"}:
            naruszenia.append((
                f"{len(jakosciowe)} pliki z wynikami jakości BEZ RunSpecu ({nazwy}) — "
                "nie da się udowodnić, że mierzyły ten sam plan, gradera i ustawienia. "
                "Historyczne artefakty można zestawić tylko jawnie", "allow_legacy"))
        elif statusy == {"identified"}:
            def _rozne(pole: str, opis: str) -> None:
                # `None` = plik nie podał tego dowodu; porównujemy tylko te,
                # które go podały. Zbiór (gradery/schematy) kanonizujemy po
                # sortowaniu — także wewnętrzna sprzeczność JEDNEGO pliku.
                warianty = []
                for f in jakosciowe:
                    w = f[pole]
                    if w is None:
                        continue
                    warianty.append(_kanoniczny(sorted(w) if isinstance(w, set) else w))
                if len(set(warianty)) > 1:
                    naruszenia.append((f"{opis} w plikach: {nazwy}", "allow_mixed"))

            _rozne("ustawienia", "różne EFEKTYWNE ustawienia pomiaru")
            # pkt 2: porównujemy tożsamość ZESTAWU UŻYTEGO. Globalny skrót
            # rejestru (skroty) jest POCHODZENIEM — jego rozjazd przy
            # identycznym zestawie nie może blokować zestawienia, bo inaczej
            # każdy niespokrewniony bump katalogu czerwieniłby merge rdzenia.
            # Dokument bez `plan_set_hash` (schema 2) NIE dostaje tej ulgi:
            # bez tożsamości zestawu zostaje dawne, ostrożniejsze porównanie.
            if all(f["plan_set"] for f in jakosciowe):
                _rozne("plan_set", "różny ZESTAW UŻYTY W PLANIE (plan_set_hash)")
                warianty_pochodzenia = {f["skroty"] for f in jakosciowe if f["skroty"]}
                pochodzenie_rozbiezne = len(warianty_pochodzenia) > 1
            else:
                _rozne("skroty", "różny zestaw zadań (CONTENT / RUBRIC / SET)")
            _rozne("gradery", "różne wersje gradera")
            _rozne("schematy", "różne wersje schematu wyniku")
            _rozne("plany", "różny plan zadań (planned_keys)")
            # Dwa pomiary tej samej warstwy `quality` jednego modelu: #34
            # zachowuje pierwszy, ale teraz wymaga jawnej zgody na zestawienie.
            per_model: dict[tuple, set[str]] = {}
            for f in jakosciowe:
                for k, sidy in f["modele"].items():
                    per_model.setdefault(k, set()).update(sidy)
            sprzeczne = [k for k, s in per_model.items() if len(s) > 1]
            if sprzeczne:
                naruszenia.append((
                    f"dwa RÓŻNE RunSpeci dla tej samej warstwy quality modelu "
                    f"{sprzeczne[0][0]!r} ({nazwy}) — raport porównywałby liczby "
                    "z różnych przebiegów", "allow_mixed"))

    dozwolone = {"allow_legacy": bool(allow_legacy), "allow_mixed": bool(allow_mixed)}
    zablokowane = [(opis, fl) for opis, fl in naruszenia if not dozwolone[fl]]
    if zablokowane:
        tekst = "\n  - ".join(
            f"{opis}  [wymaga --{fl.replace('_', '-')}]" for opis, fl in zablokowane)
        raise MergeIdentityError(
            f"MERGE FAIL-CLOSED: nie wolno zestawić tych wyników jakości.\n  - {tekst}\n"
            "Użyj `resume` do dokończenia JEDNEGO przerwanego przebiegu.")

    omijane = [opis for opis, fl in naruszenia if dozwolone[fl]]
    if omijane:
        status = "mixed" if allow_mixed else "legacy"
    elif any(f["status"] == "identified" for f in jakosciowe):
        status = "verified"
    elif jakosciowe:
        status = "unverified"
    else:
        status = "no-quality-layer"

    return {
        "status": status,
        "files": len(pliki),
        "quality_files": len(jakosciowe),
        "run_spec_ids": sorted({i for f in pliki for i in f["ids"]}),
        "allow_legacy": bool(allow_legacy),
        "allow_mixed": bool(allow_mixed),
        "wyjatki": omijane,
        "pochodzenie_rejestru_rozbiezne": pochodzenie_rozbiezne,
        "zasada": ("jeden zweryfikowany plan/gradera/ustawienia na raport; "
                   "warstwy speed/swe mogą pochodzić z osobnych przebiegów; "
                   "pochodzenie rejestru (globalny skrót katalogu) nie jest "
                   "kryterium zgodności, o ile identyczny jest zestaw użyty w planie"),
    }
