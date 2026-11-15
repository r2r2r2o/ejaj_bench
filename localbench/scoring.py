"""SCORING i podsumowania warstwy jakości (#88, P2 oceny zewnętrznej).

Wydzielone z `quality.py` DOSŁOWNIE — wzory, progi, wagi i `summarize()` bez
zmiany jednej liczby. `quality.py`, `cli.py` i `tasks_version.py` widzą te same
nazwy przez aliasy, więc `resume` liczy wynik dokładnie tą samą logiką.

`summarize()` czyta PLIKI wyników (także sprzed lat i pisane ręcznie), dlatego
każde `.get()` i każda normalizacja `score`/`level` zostały zachowane.
"""
from __future__ import annotations

from .tasks import CODING_DOMAINS, LANGUAGE_DOMAINS


# Próg zaliczenia jednostkowego zadania. Wynik poniżej traktujemy jak ZERO:
# nie ma sensu doliczać 60% punktu za odpowiedź, która jest w większości zła.
# Wartość trzymamy w jednym miejscu — inaczej log, podsumowanie i raport
# policzyłyby co innego (ten błąd już raz wystąpił przy średniej narastającej).
#
# 2/3, nie 1/2: przy 50% zadanie z PONAD POŁOWĄ błędów liczyło się jako zaliczone,
# a przy wielogrupowych `must_have` (np. 3 z 5 trafionych grup) dawało pełny
# punkt mimo braku dwóch kluczowych pojęć. 67% wymaga trafienia większości grup
# z zapasem — 3/5 = 60% już nie wystarcza, 4/5 = 80% tak.
PASS_THRESHOLD = 2 / 3


# ---------------------------------------------------------------- wagi poziomów
# Wynik jakościowy NIE jest już średnią arytmetyczną: zadanie ultra trudne waży
# więcej niż banalne. Skala wagi 1..4 (B=1, E=1.5, M=2, H=3, V=3.5, U=4), a do
# wyniku wchodzi PIERWIASTEK wagi — świadoma decyzja, nie liniowość:
#
#   * liniowo (w=4 dla U, w=1 dla B) daje stosunek 4:1 na jednym zadaniu, więc
#     model, który zawali wszystkie U, ale zaliczy B, wychodzi z sensownym
#     wynikiem — dokładnie odwrotnie niż chcemy mierzyć,
#   * pierwiastek daje 2:1, ale nadal rośnie z każdym poziomem i utrzymuje
#     proporcję 4:2.25:1.44:1 między U a B,
#   * dodatkowo waga NIE może zdominować całości: przy 1097 zadaniach U jest
#     ~100, więc liniowe 4× dałoby im ~27% wpływu mimo 9% udziału — pierwiastek
#     daje ~18%, czyli mocniej niż udział, ale bez przewrotu.
#
# `PASS_THRESHOLD` działa PRZED wagą: częściowa odpowiedź poniżej progu to 0,
# więc waga nie nagradza „prawie dobrze” na trudnym zadaniu.
LEVEL_WEIGHT = {1: 1.0, 2: 1.5, 3: 2.0, 4: 3.0, 5: 3.5, 6: 4.0}


def level_weight(level: int | None) -> float:
    """Waga poziomu (1..4); nieznany poziom traktujemy jak M — neutralnie."""
    return LEVEL_WEIGHT.get(int(level or 3), 2.0)


def weight_factor(level: int | None) -> float:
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


def effective_score(score: float | None, level: int | None = None) -> float:
    """Ocena zadania po progu i po wadze poziomu.

    Bez `level` zwraca zachowanie historyczne (waga 1) — dzięki temu stare
    wywołania i testy nie zmieniają znaczenia.
    """
    # `float(...)` PRZED porównaniem: pliki wyników pisane ręcznie albo przez
    # starsze wersje mają czasem `"score": "0.5"`. Wcześniej leciał
    # `TypeError: '>=' not supported between instances of 'str' and 'float'`
    # i wywalało CAŁE podsumowanie przebiegu.
    try:
        score = float(score or 0.0)
    except (TypeError, ValueError):
        score = 0.0
    wynik = score if score >= PASS_THRESHOLD else 0.0
    return wynik * weight_factor(level) if level else wynik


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
    return sum(1 for r in records if r.get("error") and not _jest_pominieciem(r))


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
    by_difficulty: dict[str, dict] = {}
    by_level: dict[str, dict] = {}
    for rec in records:
        if rec.get("error"):
            continue
        # `summarize()` czyta PLIKI wyników, także te sprzed lat i te pisane ręcznie.
        # `rec["domain"]`/`rec["difficulty"]` rzucały `KeyError` i wywalały CAŁE
        # podsumowanie modelu — jedna niekompletna próbka kładła raport.
        dom = by_domain.setdefault(rec.get("domain") or "?",
                                   {"score": 0.0, "max": 0.0, "count": 0, "static_count": 0})
        dom["score"] += effective_score(rec.get("score"), rec.get("level"))
        dom["max"] += weight_factor(rec.get("level")); dom["count"] += 1
        if rec.get("static_eval"):
            dom["static_count"] += 1
        dif = by_difficulty.setdefault(f"d{rec.get('difficulty') or 0}", {"score": 0.0, "max": 0.0, "count": 0})
        dif["score"] += effective_score(rec.get("score"), rec.get("level"))
        dif["max"] += weight_factor(rec.get("level")); dif["count"] += 1
        # skala B/E/M/H/V/U — po niej raportuje się trudność
        lvl = by_level.setdefault(str(rec.get("level") or 0),
                                  {"score": 0.0, "max": 0.0, "count": 0})
        lvl["score"] += effective_score(rec.get("score"), rec.get("level"))
        lvl["max"] += weight_factor(rec.get("level")); lvl["count"] += 1
    for group in (by_domain, by_difficulty, by_level):
        for value in group.values():
            value["pct"] = round(100.0 * value["score"] / value["max"], 2) if value["max"] else 0.0
    poziomy = {1: "łatwe", 2: "średnie", 3: "trudne", 4: "bardzo trudne", 5: "ekstremalne"}
    for key, value in by_difficulty.items():
        try:
            value["label"] = poziomy.get(int(key.lstrip("d")), key)
        except ValueError:
            value["label"] = key
    for value in by_domain.values():
        sc = value.get("static_count", 0)
        value["static"] = sc == value["count"] > 0        # cała domena statyczna
        value["mixed"] = 0 < sc < value["count"]          # część wykonana, część opisowa
    # skala B/E/M/H/V/U: litera + nazwa + kolejność (raport sortuje po numerze)
    from .tasks import LEVELS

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
    # Ile zadań model MIAŁ odpowiedzieć: ocenione + błędy modelu + anulowane
    # + pominięcia toolchainowe. To pokrycie, nie liczba rekordów — po `cancel()`
    # anulowane nie mają rekordu, więc `len(records)` byłoby mylące.
    _zapisane = (len(answered)
                 + (_count_infra(records, "llm") if model_errors is None else model_errors)
                 + aborted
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
    return {
        "ok": True,
        "score": round(total, 3),
        "max": round(max_w, 3),
        "pct": round(100.0 * total / max_w, 2) if max_w else 0.0,
        # wynik nieważony zostaje dla porównań z archiwalnymi przebiegami
        # 2 miejsca, nie 1: użytkownik zażądał dwóch miejsc po przecinku WSZĘDZIE,
        # gdzie pojawia się wynik. To pole trafia do JSON-a i było jedynym miejscem
        # w całym raporcie z jednym miejscem (66.7 vs 66.67 obok siebie w tym samym
        # pliku — mylące przy porównywaniu z archiwum).
        "pct_unweighted": round(100.0 * total_flat / len(answered), 2) if answered else 0.0,
        "score_unweighted": round(total_flat, 3),
        "max_unweighted": float(len(answered)),
        # `model_errors` = wyłącznie błędy modelu/serwera. POMINIĘCIA (brak toolchainu)
        # liczymy osobno: w plikach sprzed rozdziału obu liczników `model_errors`
        # zawiera jedno i drugie, więc dla starych przebiegów wyprowadzamy podział
        # z treści rekordu — bez tego raport dalej twierdziłby „błąd serwera/timeout”.
        "model_errors": _count_infra(records, "llm") if model_errors is None else model_errors,
        "infra_skips": _count_infra(records, "toolchain") if infra_skips is None else infra_skips,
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
        "by_domain": by_domain,
        "by_category": by_domain,           # zgodnosc ze starym raportem
        "by_difficulty": by_difficulty,
        # izolacja kontekstu: ile zadań faktycznie startowało z czystego stanu
        "context_cleared_tasks": sum(1 for r in answered if r.get("context_cleared")),
        "context_isolation_ok": bool(answered) and all(r.get("context_cleared") for r in answered),
        "context_reset_note": next((r.get("context_reset_unsupported") for r in answered
                                    if r.get("context_reset_unsupported")), None),
        "coding_pct": coding_pct,
        "coding_tasks": coding_n,
        "language_pct": lang_pct,
        "language_tasks": lang_n,
        "tasks": records,
        "by_level": by_level,
        "avg_decode_tps": _avg([r.get("decode_tps") for r in answered]),
        "avg_ttft_s": _avg([r.get("ttft_s") for r in answered]),
        "total_wall_s": round(sum(r.get("wall_s") or 0 for r in records), 1),
        # sumy tokenów: „ile model przeczytał i napisał”, potrzebne do oceny kosztu
        "tokens_in_total": sum(int(r.get("tokens_in") or 0) for r in records),
        "tokens_out_total": sum(int(r.get("tokens_out") or 0) for r in records),
        "tasks_with_in_tokens": sum(1 for r in records if r.get("tokens_in") is not None),
        # zaliczone / częściowe / oblane — po ludzku, nie tylko średnia
        # kubełki PO PROGU (PASS_THRESHOLD): ± = >= 67% i < 100%
        "passed": sum(1 for r in answered if _score_of(r) >= 0.999),
        "partial": sum(1 for r in answered if PASS_THRESHOLD <= _score_of(r) < 0.999),
        "failed": len(answered) - sum(1 for r in answered if _score_of(r) >= 0.999)
                  - sum(1 for r in answered if PASS_THRESHOLD <= _score_of(r) < 0.999),
        "duration_s": round(sum(r.get("wall_s") or 0 for r in records), 1),
    }


def _avg(values: list) -> float | None:
    vals = [v for v in values if v]
    return round(sum(vals) / len(vals), 2) if vals else None
