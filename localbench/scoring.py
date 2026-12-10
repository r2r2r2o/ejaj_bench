"""Punktacja i podsumowania warstwy jakości, współdzielone przez log i `resume`.

`summarize()` czyta też starsze i ręcznie zapisane pliki wyników, dlatego
normalizuje `score` i `level`.
"""
from __future__ import annotations

import math

from .pokrycie import BAZA_PLAN, BAZA_ZAPISANE, stan_pokrycia
from .tasks import CODING_DOMAINS, LANGUAGE_DOMAINS


# Próg klasyfikacji zadania w logu, licznikach i audytach. Nie zeruje punktów.
PASS_THRESHOLD = 2 / 3


# ---------------------------------------------------------------- wagi poziomów
# Wynik jakościowy NIE jest już średnią arytmetyczną: zadanie ultra trudne waży
# więcej niż banalne. Skala wagi 1..4 (B=1, E=1.5, M=2, H=3, V=3.5, U=4), a do
# wyniku wchodzi PIERWIASTEK wagi — świadoma decyzja, nie liniowość:
#
#   * liniowe wagi U:B dają stosunek 4:1; pierwiastkowe dają 2:1.
#     Dla U/V/H/M/E/B współczynniki to odpowiednio około
#     2.000/1.871/1.732/1.414/1.225/1.000, nadal rosnące z poziomem.
#   * Dla fikcyjnego zestawu 100 U i 997 B udział możliwych punktów U wynosi
#     około 28.63% przy wagach liniowych i 16.71% po pierwiastku. Jest to
#     przykład zależny od składu zestawu, nie ogólne ograniczenie dominacji.
#
LEVEL_WEIGHT = {1: 1.0, 2: 1.5, 3: 2.0, 4: 3.0, 5: 3.5, 6: 4.0}


def level_weight(level: int | None) -> float:
    """Waga poziomu (1..4); nieznany poziom traktujemy jak M — neutralnie."""
    return LEVEL_WEIGHT.get(int(level or 3), 2.0)


def weight_factor(level: int | str | None) -> float:
    """Czynnik wchodzący do wyniku: PIERWIASTEK wagi poziomu.

    Brak poziomu (None/0) to zapis historyczny bez informacji o trudności —
    wtedy waga musi być neutralna (1.0), inaczej stare rekordy i testy
    dostawałyby po cichu mnożnik √2 „średniego” poziomu.
    """
    if not level:
        return 1.0
    # `int(...)`: pliki wyników mają czasem `"level": "2"`. `"2"` działało
    # przez przypadek (dict ma klucz "2" i klucz 2 osobno — wynik był NEUTRALNY
    # zamiast √2), a `"x"` rzucało `ValueError` i kładło całe podsumowanie.
    try:
        level = int(level)
    except (TypeError, ValueError):
        return 1.0
    if level <= 0:
        return 1.0
    return level_weight(level) ** 0.5


def _level_of(rec: dict) -> int:
    """`level` rekordu jako liczba całkowita — `"2"`/`null`/brak → 0."""
    try:
        return int(rec.get("level") or 0)
    except (TypeError, ValueError):
        return 0


def _score_of(rec: dict) -> float:
    """`score` rekordu jako liczba — odpornie na pliki z innego formatu.

    Pliki wyników bywają pisane ręcznie albo przez starsze wersje: `"score": "0.5"`,
    `null`, brak pola. Wszystkie porównania progowe muszą przejść przez to,
    bo `"0.5" >= 0.999` rzuca `TypeError` i wywala całe podsumowanie.
    """
    try:
        return float(rec.get("score") or 0.0)
    except (TypeError, ValueError):
        return 0.0


def effective_score(score: float | str | None, level: int | str | None = None) -> float:
    """Proporcjonalne punkty zadania po uwzględnieniu wagi poziomu.

    `PASS_THRESHOLD` nie zmienia punktów. Bez `level` obowiązuje waga 1.
    """
    # Starsze i ręcznie zapisane pliki mogą zawierać `"score": "0.5"`.
    try:
        score = float(score or 0.0)
    except (TypeError, ValueError):
        score = 0.0
    return score * weight_factor(level) if score > 0.0 else 0.0


def score_pct(records: list[dict]) -> float:
    """JEDEN wzór na wynik procentowy — 100 × (punkty ważone / możliwe ważone).

    Wszystkie miejsca, które pokazują „procent”, muszą wołać tę funkcję: wiersz
    postępu, podsumowanie na ekranie, `summarize` i raport. Wcześniej wiersz
    postępu liczył średnią WAŻONĄ, choć opisywał ją jako „suma ocen / liczba zadań”,
    a `summarize` zwracał surowe `score`/`max` obok ważonego `pct` — trzy liczby,
    jedna nazwa „wynik”. `records` bez `error=True` (błędy nie wchodzą do mianownika).
    """
    answered = [r for r in records if not r.get("error")]
    mozliwe = sum(weight_factor(r.get("level")) for r in answered)
    if not mozliwe:
        return 0.0
    punkty = sum(effective_score(r.get("score"), r.get("level")) for r in answered)
    # Dwa miejsca, nie jedno: przy jednym 2/3 wypadało jako „66.70%”, więc
    # log i podsumowanie pokazywały 66,70% tam, gdzie naprawdę jest 66,67%.
    return round(100.0 * punkty / mozliwe, 2)


def weighted_pct(records: list[dict]) -> tuple[float, float, float]:
    """Wynik ważony: (procent, suma punktów, suma możliwych).

    W mianowniku są także zadania NIEZALICZONE — inaczej model, który pominął
    najtrudniejsze zadania, miałby zawyżony wynik.
    """
    punkty = sum(effective_score(r.get("score"), r.get("level")) for r in records)
    mozliwe = sum(weight_factor(r.get("level")) for r in records)
    return (100.0 * punkty / mozliwe if mozliwe else 0.0), punkty, mozliwe


# ------------------------------------------------------- v3: OSOBNA samoocena
# Twarda zasada: te funkcje czytają WYŁĄCZNIE pola `self_grade_*` i nigdy
# nie mieszają ich z `score`, `pct`, `max` ani z wagą rankingu jakości.
def self_grade_value(rec: dict) -> float | None:
    raw = rec.get("self_grade_pct")
    if isinstance(raw, bool):
        return None
    try:
        v = float(raw)
    except (TypeError, ValueError, OverflowError):
        return None
    if not math.isfinite(v) or not 0.0 <= v <= 100.0:
        return None
    return v


def self_grade_numeric_count(records: list[dict]) -> int:
    """Liczba wartości przyjętych przez filtr średniej, nie pomiar jakości."""
    return sum(not r.get("error") and self_grade_value(r) is not None for r in records)


def _self_grade_signed_mean(records: list[dict], field: str) -> float | None:
    """Średnia diagnostyki różnic w [-1,1], bez booli i niepoprawnych liczb."""
    values = []
    for record in records:
        raw = record.get(field)
        if isinstance(raw, bool) or not isinstance(raw, (int, float)):
            continue
        try:
            value = float(raw)
        except (TypeError, ValueError, OverflowError):
            continue
        if math.isfinite(value) and -1.0 <= value <= 1.0:
            values.append(value)
    return round(sum(values) / len(values), 4) if values else None


def self_grade_weighted_pct(records: list[dict]) -> float | None:
    """Skumulowana samoocena wg skali trudności: 100·Σ(s_i·w_i)/Σw_i.

    `w_i = sqrt(LEVEL_WEIGHT[level])` — ta sama waga co w jakości, ale
    Licznik to SAMOOCENA, nie `score`. Wynik ma wagę 0 w rankingu.
    """
    licznik = 0.0
    mianownik = 0.0
    for r in records:
        if r.get("error"):
            continue
        v = self_grade_value(r)
        if v is None:
            continue
        w = weight_factor(r.get("level"))
        licznik += (v / 100.0) * w
        mianownik += w
    return round(100.0 * licznik / mianownik, 2) if mianownik else None


def self_grade_mean_pct(records: list[dict]) -> float | None:
    vals = [self_grade_value(r) for r in records if not r.get("error")]
    vals = [v for v in vals if v is not None]
    return round(sum(vals) / len(vals), 2) if vals else None


def self_grade_by_level(records: list[dict]) -> dict[str, dict]:
    """`count`: rekordy bez error; `numeric_count`: przyjęte wartości liczbowe.

    Licznik numeryczny nie dowodzi poprawnego wykonania lub kalibracji;
    zgodnie z filtrem średniej nie sprawdza `self_grade_error`.
    """
    out: dict[str, dict] = {}
    for r in records:
        if r.get("error"):
            continue
        k = str(_level_of(r))
        e = out.setdefault(k, {"count": 0, "numeric_count": 0, "pct": None})
        e["count"] += 1
        e["numeric_count"] += int(self_grade_value(r) is not None)
    for k, e in out.items():
        sub = [r for r in records if not r.get("error") and str(_level_of(r)) == k]
        e["pct"] = self_grade_weighted_pct(sub)
        e["mean_pct"] = self_grade_mean_pct(sub)
    return out


def _count_infra(records: list[dict], kind: str) -> int:
    """Ile rekordów to błąd modelu (`llm`) albo pominięcie (`toolchain`).

    Działa też na plikach sprzed rozdziału liczników: stary przebieg nie miał pola
    `_infra`, ale zostawił ślad w `detail` — „POMINIĘTO: INFRASTRUKTURA: brak
    kompilatora…” to pominięcie, a „BLAD: …” to błąd modelu. Rozpoznajemy po treści,
    więc archiwalne wyniki też da się rozliczyć uczciwie.
    """
    def _jest_pominieciem(r: dict) -> bool:
        detail = str(r.get("detail", ""))
        return detail.startswith("POMINIĘTO") or "INFRASTRUKTURA" in detail[:80]

    if kind == "toolchain":
        return sum(1 for r in records if r.get("error") and _jest_pominieciem(r))
    return sum(1 for r in records if r.get("error") and not _jest_pominieciem(r)
               and r.get("grade_status") != "grader_error")


def _skip_reasons(records: list[dict]) -> dict[str, int]:
    """Pominięcia w rozbiciu na dziedziny — „brak czego” ma być widać od razu."""
    powody: dict[str, int] = {}
    for r in records:
        if r.get("error") and (str(r.get("detail", "")).startswith("POMINIĘTO")
                               or "INFRASTRUKTURA" in str(r.get("detail", ""))[:80]):
            domena = str(r.get("domain") or "?")
            powody[domena] = powody.get(domena, 0) + 1
    return dict(sorted(powody.items(), key=lambda kv: -kv[1]))


def summarize(records: list[dict], model_errors: int | None = None,
              partial_abort: str = "", infra_skips: int | None = None,
              aborted: int = 0, planned: int | None = None) -> dict:
    """Liczy podsumowanie jakości z listy rekordów zadań.

    Wydzielone z `run_quality`, żeby `localbench resume` liczył wynik **dokładnie tą samą
    logiką** (bez kopiowania wzorów). Rekordy z `error=True` nie wchodzą do mianownika.
    """
    by_domain: dict[str, dict] = {}
    by_level: dict[str, dict] = {}
    for rec in records:
        if rec.get("error"):
            continue
        # `summarize()` czyta PLIKI wyników, także te sprzed lat i te pisane ręcznie.
        # `rec["domain"]` rzucało `KeyError` i wywalało CAŁE podsumowanie modelu —
        # jedna niekompletna próbka kładła raport. Stare pliki mogą mieć dodatkowe,
        # dziś nieużywane pole trudności: jest ignorowane (poziom idzie z `level`).
        dom = by_domain.setdefault(rec.get("domain") or "?",
                                   {"score": 0.0, "max": 0.0, "count": 0, "static_count": 0})
        dom["score"] += effective_score(rec.get("score"), rec.get("level"))
        dom["max"] += weight_factor(rec.get("level")); dom["count"] += 1
        if rec.get("static_eval"):
            dom["static_count"] += 1
        # skala B/E/M/H/V/U — jedyna skala trudności (2026-11-26)
        lvl = by_level.setdefault(str(rec.get("level") or 0),
                                  {"score": 0.0, "max": 0.0, "count": 0})
        lvl["score"] += effective_score(rec.get("score"), rec.get("level"))
        lvl["max"] += weight_factor(rec.get("level")); lvl["count"] += 1
    for group in (by_domain, by_level):
        for value in group.values():
            value["pct"] = round(100.0 * value["score"] / value["max"], 2) if value["max"] else 0.0
    # v3: samoocena per poziom — OSOBNA kolumna, bez wpływu na `pct` powyżej.
    _sg_levels = self_grade_by_level(records)
    for key, value in by_level.items():
        sg = _sg_levels.get(key) or {}
        value["self_grade_pct"] = sg.get("pct")
        value["self_grade_mean_pct"] = sg.get("mean_pct")
        value["self_grade_count"] = sg.get("count", 0)
    for value in by_domain.values():
        sc = value.get("static_count", 0)
        value["static"] = sc == value["count"] > 0        # cała domena statyczna
        value["mixed"] = 0 < sc < value["count"]          # część wykonana, część opisowa
    # skala B/E/M/H/V/U: litera + nazwa + kolejność (raport sortuje po numerze)
    from .tasks import LEVELS
    from .v3.config import v3_status
    _v3 = v3_status()

    for key, value in by_level.items():
        try:
            num = int(key)
        except ValueError:
            num = 0
        letter, name = LEVELS.get(num, ("?", "?"))
        value["num"] = num
        value["letter"] = letter
        value["label"] = name

    def _group_pct(domains_set: list[str]) -> tuple[float | None, int]:
        # `.get()` — jak w reszcie `summarize()`: pliki wyników bywają niekompletne,
        # a `KeyError` na jednej próbce kładł CAŁE podsumowanie modelu.
        sub = [r for r in records if r.get("domain") in domains_set and not r.get("error")]
        if not sub:
            return None, 0   # brak zadań w tej grupie ≠ 0% (nie zaniżamy wyniku)
        pkt = sum(effective_score(r.get("score"), r.get("level")) for r in sub)
        moz = sum(weight_factor(r.get("level")) for r in sub)
        return round(100.0 * pkt / moz if moz else 0.0, 1), len(sub)

    coding_pct, coding_n = _group_pct(CODING_DOMAINS)
    lang_pct, lang_n = _group_pct(LANGUAGE_DOMAINS)

    # błędy infrastruktury (timeout serwera, utrata połączenia) nie są odpowiedziami modelu:
    # liczymy je osobno i wyłączamy z mianownika, żeby nie zaniżały jakości
    answered = [r for r in records if not r.get("error")]
    total = sum(effective_score(r.get("score"), r.get("level")) for r in answered)
    max_w = sum(weight_factor(r.get("level")) for r in answered)
    total_flat = sum(effective_score(r.get("score")) for r in answered)
    grader_errors = sum(1 for r in records if r.get("error") and r.get("grade_status") == "grader_error")
    # Ile zadań model MIAŁ odpowiedzieć: ocenione + błędy modelu + anulowane
    # + pominięcia toolchainowe. To pokrycie, nie liczba rekordów — po `cancel()`
    # anulowane nie mają rekordu, więc `len(records)` byłoby mylące.
    _zapisane = (len(answered)
                 + (_count_infra(records, "llm") if model_errors is None else model_errors)
                 + aborted + grader_errors
                 + (_count_infra(records, "toolchain") if infra_skips is None else infra_skips))
    # ── WADA #72: mianownikiem pokrycia jest liczba WYBRANYCH ZADAŃ ──
    # Zmierzone (ocena zewnętrzna): wybrano 100 zadań, model odpowiedział na 30,
    # potem padły 3 odpowiedzi i pętla się przerwała. Raport pokazał
    # `expected_tasks = 33` i `coverage_pct = 90,91%` — czyli 67 zadań, których
    # NIGDY NIE WYSŁANO, po prostu zniknęło z rachunku. Bramka pokrycia w
    # `report.py` ma próg 90%, więc taki przebieg przechodził jako pełnowartościowy.
    #
    # Poprawne mianownik to `planned` (ile zadań wybrano do przebiegu), gdy jest
    # znane. `_zapisane` zostaje jako pole diagnostyczne („ile wiemy”).
    _expected = planned if (planned and planned > _zapisane) else _zapisane
    # ── JEDNA definicja wyniku ───────────────────────────────────────────────
    # Wcześniej `score`/`max` były sumami BEZ wag, a `pct` liczyło się Z wagami:
    # w przebiegu 20261111 raport pokazywał jednocześnie 326/1076 (30,3% z dzielenia)
    # i 27,9% (`pct`). Dwie liczby w jednym wierszu, różniące się o 2,4 pkt proc.,
    # to zaproszenie do pomyłki przy porównywaniu modeli i przy publikacji.
    # Teraz `score`/`max` to sumy WAŻONE (te same, z których powstaje `pct`),
    # a wynik nieważony zostaje wyłącznie jako pole porównawcze z archiwum.
    wynik = {
        "ok": True,
        "score": round(total, 3),
        "max": round(max_w, 3),
        "pct": round(100.0 * total / max_w, 2) if max_w else 0.0,
        # wynik nieważony stosuje tę samą punktację, tylko bez wag poziomów
        # 2 miejsca, nie 1: użytkownik zażądał dwóch miejsc po przecinku WSZĘDZIE,
        # gdzie pojawia się wynik. To pole trafia do JSON-a i było jedynym miejscem
        # w całym raporcie z jednym miejscem (66.7 vs 66.67 obok siebie w tym samym
        # pliku — mylące przy porównywaniu z archiwum).
        "pct_unweighted": round(100.0 * total_flat / len(answered), 2) if answered else 0.0,
        # v3 — OSOBNA samoocena jakości. `waga_w_rankingu` jest stale 0.0;
        # żadne z tych pól nie wchodzi do score/max/pct/by_level[].pct.
        "self_grade_pct": self_grade_mean_pct(answered),
        "self_grade_weighted_pct": self_grade_weighted_pct(answered),
        # To akceptacja wartości numerycznej, a nie dowód udanego self-grade.
        "self_grade_numeric_count": sum(g["numeric_count"] for g in _sg_levels.values()),
        "self_grade_weight_in_ranking": 0.0,
        "self_grade_by_level": _sg_levels,
        # Tylko jawny bool True jest pozytywną deklaracją; reszta pozostaje
        # w mianowniku odpowiedzi, lecz nie oznacza dowiedzionej porażki.
        "self_grade_gate_ok_tasks": sum(1 for r in answered if r.get("self_grade_gate_ok") is True),
        "self_grade_gate_ok_pct": round(
            100.0 * sum(1 for r in answered if r.get("self_grade_gate_ok") is True) / len(answered), 2)
            if answered else None,
        "self_grade_context_cleared_pct": round(
            100.0 * sum(1 for r in answered if r.get("self_grade_context_cleared") is True) / len(answered), 2)
            if answered else None,
        "self_grade_bias_mean": _self_grade_signed_mean(answered, "self_grade_bias"),
        "self_grade_calibration_gap_mean": _self_grade_signed_mean(answered, "self_grade_calibration_gap"),
        "score_unweighted": round(total_flat, 3),
        "max_unweighted": float(len(answered)),
        # `model_errors` = wyłącznie błędy modelu/serwera. POMINIĘCIA (brak toolchainu)
        # liczymy osobno: w plikach sprzed rozdziału obu liczników `model_errors`
        # zawiera jedno i drugie, więc dla starych przebiegów wyprowadzamy podział
        # z treści rekordu — bez tego raport dalej twierdziłby „błąd serwera/timeout”.
        "model_errors": _count_infra(records, "llm") if model_errors is None else model_errors,
        "infra_skips": _count_infra(records, "toolchain") if infra_skips is None else infra_skips,
        "grader_errors": grader_errors,
        # skąd dokładnie te pominięcia — po domenie, żeby od razu było widać,
        # którego kompilatora brakuje („c: 10, cpp: 8, postgres: 3”)
        "infra_reasons": _skip_reasons(records),
        "partial_abort": partial_abort,
        "answered_tasks": len(answered),
        "total_tasks": len(records),
        # POKRYCIE: ile zadań, które model MIAŁ odpowiedzieć, faktycznie ma ocenę.
        # Mianownik `max` liczy się tylko z zadań ocenionych — bez tego pola model,
        # któremu przebieg przerwał się po 4 zadaniach (wszystkie trafione), miałby
        # 100% i wygrałby ranking z modelem ocenionym na 1452 zadaniach. Zmierzone:
        # 4/4 trafione = 100,0% vs 6/10 trafionych = 60,0%.
        "coverage_pct": round(100.0 * len(answered) / _expected, 2) if _expected else 0.0,
        "expected_tasks": _expected,
        # ile zadań w ogóle NIE ZOSTAŁO WYSŁANYCH (przerwanie, błąd) — tego brakowało:
        "not_sent_tasks": max(0, _expected - _zapisane),
        "planned_tasks": planned,
        # PUNKT 3 KONTRAKTU: NAZWISKO mianownika. `planned` od wołającego to
        # deklaracja planu; bez niego `_expected` to tylko to, co zapisaliśmy,
        # a `coverage_pct == 100,00` znaczy „każda znana odpowiedź ma ocenę”,
        # a NIE „każde zaplanowane zadanie wysłano”. Raport i audyt czytają to
        # pole przez `localbench.pokrycie.stan_pokrycia` — jedno miejsce.
        "coverage_basis": BAZA_PLAN if planned else BAZA_ZAPISANE,
        "by_domain": by_domain,
        "by_category": by_domain,           # zgodnosc ze starym raportem
        # Liczniki zapisanych flag, nie niezależna weryfikacja czystości KV.
        "context_cleared_tasks": sum(1 for r in answered if r.get("context_cleared") is True),
        "context_isolation_ok": bool(answered) and all(r.get("context_cleared") is True for r in answered),
        "context_reset_note": next((r.get("context_reset_unsupported") for r in answered
                                    if r.get("context_reset_unsupported")), None),
        "coding_pct": coding_pct,
        "coding_tasks": coding_n,
        "language_pct": lang_pct,
        "language_tasks": lang_n,
        "tasks": records,
        "by_level": by_level,
        "v3": _v3,
        "v3_interface_version": _v3["interface_version"],
        "v3_protocol": _v3["protocol"],
        "avg_decode_tps": _avg([r.get("decode_tps") for r in answered]),
        # P4: średni prefill z zadań (uzupełnia tabelę, gdy nie ma warstwy speed).
        "avg_prefill_tps": _avg([r.get("prefill_tps") for r in answered]),
        "avg_ttft_s": _avg([r.get("ttft_s") for r in answered]),
        "total_wall_s": round(sum(r.get("wall_s") or 0 for r in records), 1),
        # sumy tokenów: „ile model przeczytał i napisał”, potrzebne do oceny kosztu
        "tokens_in_total": sum(int(r.get("tokens_in") or 0) for r in records),
        "tokens_out_total": sum(int(r.get("tokens_out") or 0) for r in records),
        "tasks_with_in_tokens": sum(1 for r in records if r.get("tokens_in") is not None),
        # Klasyfikacja diagnostyczna (± od PASS_THRESHOLD), niezależna od punktów.
        "passed": sum(1 for r in answered if _score_of(r) >= 0.999),
        "partial": sum(1 for r in answered if PASS_THRESHOLD <= _score_of(r) < 0.999),
        "failed": len(answered) - sum(1 for r in answered if _score_of(r) >= 0.999)
                  - sum(1 for r in answered if PASS_THRESHOLD <= _score_of(r) < 0.999),
        "duration_s": round(sum(r.get("wall_s") or 0 for r in records), 1),
    }
    # Stan liczony Z TEJ SAMEJ definicji co w raporcie, CLI i audycie
    # (`localbench.pokrycie`) — nie druga, równoległa interpretacja progu.
    wynik["coverage_state"] = stan_pokrycia(wynik)
    return wynik


def _avg(values: list) -> float | None:
    vals = [v for v in values if v]
    return round(sum(vals) / len(vals), 2) if vals else None
