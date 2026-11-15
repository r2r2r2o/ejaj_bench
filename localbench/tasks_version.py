"""Wersjonowanie zestawu pytań — rdzeń (importowany przez `runner` i `cli`).

Dlaczego w pakiecie, a nie w `tools/`: liczy to `runner._task_set_version()`
przy KAŻDYM przebiegu. Import z `tools/` działa tylko wtedy, gdy katalog
roboczy jest katalogiem repozytorium — czyli wersja po cichu znikałaby
w każdym innym układzie, a plik wynikowy twierdziłby, że jest „bez wersji”.
Narzędzie `tools/tasks_version.py` jest teraz cienką nakładką CLI na ten moduł.

Trzy skróty, bo zmieniają się z różnych powodów:
  CONTENT — prompt/tytuł/wzorzec. Zmiana = inne pytanie.
  RUBRIC  — mechanizm oceny. Zmiana = ta sama odpowiedź może dostać inny wynik.
  SET     — skrót nad całością, identyfikuje "wydanie" zestawu.
"""
from __future__ import annotations

import hashlib
import json
import os
import sys

def _h(*czesci: object) -> str:
    """SHA-256 po kolejnych częściach, rozdzielonych znakiem NUL.

    NUL jest separatorem, bo nie występuje w tekstach zadań — bez niego
    ("ab", "c") i ("a", "bc") dałyby ten sam skrót.
    """
    m = hashlib.sha256()
    for c in czesci:
        m.update(str(c).encode("utf-8"))
        m.update(b"\x00")
    return m.hexdigest()


PROBKI = {
    "pusta": "",
    "wzorzec": None,          # uzupełniane z zadania
    "odmowa": "Nie wiem, nie potrafię odpowiedzieć.",
    "belkot": "abc xyz 123 qwerty",
    "krotka": "Tak.",
    # ARTEFAKTY, KTÓRE UDAWAŁY ODPOWIEDŹ — każdy z nich dawał punkty w rejestrze
    # i ŻADEN nie był wykrywany przez manifest, bo próbki ich nie zawierały:
    #   „()()()"                  -> 0,75 w rx-slowa-palindrom (wzorzec regex,
    #                                który dopasowuje pusty ciąg = dopasowuje wszystko)
    #   „1. ⏎2. ⏎3."               -> 1,00 w 11 zadaniach (numery punktów jako wynik)
    #   „- ⏎- ⏎-"                  -> to samo dla listy z myślnikami
    #   „| a | b |⏎|---|---|"      -> pusta tabela jako odpowiedź
    # Bez tych próbek zmiana kryteriów w `rx()` NIE zmieniała RUBRIC — czyli
    # manifest twierdziłby, że zestaw jest ten sam, choć ocena się zmieniła.
    "numeracja": "1. \n2. \n3. ",
    "myslniki": "- \n- \n- ",
    "pusty_wzorzec": "()()()",
    "pusta_tabela": "| a | b |\n|---|---|",
}

# Ile synonimów sondować łącznie na zadanie. Każdy synonim to jedna próbka,
# bo dopisanie/uszunięcie JEDNEGO synonimu musi zmienić zachowanie oceniacza.
# 40 pokrywa większość zadań; reszta (bardzo rozbudowane wzorce) jest
# reprezentowana przez próbkę „wzorzec” i próbki grupowe.
MAX_SYNONIMOW = 40


def _probki_dla(zad) -> dict[str, str]:
    """Próbki do pomiaru zachowania oceniacza.

    Kluczowa część: **jedno słowo-klucz na każdą grupę oceniacza**.
    Bez tego drobne zmiany wzorca pozostawały niewykryte — zmierzone:
    usunięcie „kontekst” z grupy „generowanie” w `llm-rag` nie zmieniało
    ŻADNEJ z próbek ogólnych („pusta”, „belkot”, „odmowa”, cały wzorzec),
    bo cały wzorzec dalej pasował, a próbki ogólne nie zawierały tego słowa.
    A właśnie takie zmiany są najczęstsze: ktoś dopisuje synonim albo usuwa
    zbyt łagodne słowo. Sondowanie po jednym słowie na grupę sprawia, że
    każda grupa musi „zapracować” na swój wynik osobno.
    """
    from localbench.quality import _evaluate  # noqa: F401  (spójność importu)

    out = dict(PROBKI)
    wz = (getattr(zad, "solution", None) or getattr(zad, "expect", None) or "")
    out["wzorzec"] = str(wz)[:4000]

    # ── WADA #80: RUBRIC nie widział zmiany oceny RELACYJNEJ ──
    # Zmierzone przy #79: zamiana ewaluatora `wiedza-daty` z `any_group` na
    # `ordered_years` (naprawa „lata w złej kolejności dostawały 1.0") NIE
    # zmieniła rubric_hash — wszystkie dotychczasowe próbki dawały 0.0 albo 1.0
    # w OBU wersjach. Manifest twierdziłby, że to ten sam zestaw zadań.
    # Dokładamy kontrprzykłady zbudowane z odpowiedzi referencyjnej. Próbki
    # relacyjne (zamiana par / zła kolejność) trafiają TYLKO do zadań, które
    # faktycznie mają taką relację. `rel_zanegowane` jest celowo wspólna dla
    # całego zbioru: to NOWY pomiar zachowania każdego ewaluatora (ocena, pkt 1:
    # „negation fixtures"), więc jednorazowo zmienia RUBRIC wszystkich zadań —
    # przy bumpie manifestu jest to pożądane, nie jest to szum w rodzaju #74.
    import re as _re
    _wz_txt = str(wz)
    _lata = _re.findall(r"\b(?:1\d{3}|20\d{2})\b", _wz_txt)
    if len(_lata) >= 2:
        out["rel_zla_kolejnosc"] = " / ".join(reversed(_lata))
    _pary = _re.findall(r"([\wĄĆĘŁŃÓŚŹŻąćęłńóśźż]+)\s*:\s*([\wĄĆĘŁŃÓŚŹŻąćęłńóśźż ]+)", _wz_txt)
    if len(_pary) >= 2:
        _wartosci = [w.strip() for _k, w in _pary]
        _przesuniete = _wartosci[1:] + _wartosci[:1]
        out["rel_zamiana_par"] = ", ".join(
            f"{k.strip()}: {w}" for (k, _), w in zip(_pary, _przesuniete))
    # Negacja i parafraza też muszą „zapracować" na wynik osobno (ocena, pkt 1:
    # „meaningful wrong-answer, relationship-swap, negation and paraphrase
    # fixtures"). Bez nich zaprzeczenie w jednej parze dawało 0.75 > progu 2/3.
    if _wz_txt.strip():
        out["rel_zanegowane"] = "Nie " + _wz_txt.strip()[:200]
        # Dokładna fraza z `tools/audit_answers.py::build_cases` (próbka
        # „zaprzeczenie"). Zmierzone: sama próbka „Nie <wzorzec>" NIE wykryła
        # rozszerzenia listy słów zaprzeczenia o „nieprawda" — obie wersje
        # ewaluatora dawały na niej 0.0, więc rubric_hash stał w miejscu.
        out["rel_odwrocony_sens"] = (_wz_txt.strip()[:200]
                                    + " To nieprawda, jest dokładnie odwrotnie.")

    # Słowa-klucze deklarowane przez oceniacz (kw() ma atrybut `pairs`,
    # must_have() — `requires`). To najpewniejsze źródło.
    grupy: list[list[str]] = []
    pary = getattr(zad.evaluator, "pairs", None)
    if pary:
        grupy = [list(w) for _lbl, w in pary]
    else:
        wym = getattr(zad.evaluator, "requires", None)
        if wym:
            for g in wym:
                grupy.append([g] if isinstance(g, str) else [x for x in g if isinstance(x, str)])

    if not grupy:
        # Oceniacz bez deklaracji (lambda) — bierzemy słowa ze wzorca.
        import re
        slowa = re.findall(r"[\wąćęłńóśźż]{4,}", wz.lower())
        unikalne = list(dict.fromkeys(slowa))
        grupy = [[w] for w in unikalne]

    # KAŻDY synonim osobno, nie tylko pierwszy z grupy.
    # Zmierzone: branie pierwszego synonimu nie wykrywało usunięcia „kontekst”
    # z grupy ["generuj", "prompt", "kontekst", ...] — bo próbką było „generuj”,
    # a „kontekst” nigdy nie trafiał do zestawu próbek. A to właśnie dodawanie
    # i usuwanie pojedynczych synonimów jest najczęstszą zmianą wzorca.
    idx = 0
    for _i, synonimy in enumerate(grupy):
        for kandydat in synonimy:
            if idx >= MAX_SYNONIMOW:
                break
            kandydat = str(kandydat)
            if len(kandydat) < 3 or kandydat.replace(".", "").isdigit():
                continue
            out[f"s{idx}"] = kandydat
            idx += 1
    return out


def _static_eval_zadania(zad) -> bool:
    """Czy zadanie jest oznaczone jako oceniane statycznie (bez wykonania).

    Source of truth jest ten sam co w `quality` i w raporcie: tag `statyczna`.
    """
    return "statyczna" in (getattr(zad, "tags", None) or [])


# ── WADA #85: RUBRIC nie widział MECHANIZMU GRADERA ──
# Zmierzone: dla każdego zadania wykonawczego `beh` miało wyłącznie
# `wykonawcze:<kind>:<tryb>`. Przejście z #76 (podpisany rejestr w jednym
# procesie) na #85 (RPC DANYCH, asercje w rodzicu) zostawiłoby rubric_hash
# BEZ ZMIAN — 62 zadania kodowe wyglądałyby jak ten sam zestaw, mimo że
# werdykt dla ataku V3 odwrócił się z 1.0 na 0.0. To #80 na poziomie warstwy.
#
# Dokładamy ZMIERZONY kontrprzykład: dokładnie ten kod, który w #76 dawał
# `passed=True` bez rozwiązania. Wynik jest mierzony RAZ (lru_cache), bo
# mechanizm jest współdzielony przez wszystkie zadania wykonawcze.
_PROBKI_GRADERA = {
    # Skan ramek -> __defaults__ -> kradzież klucza -> podpisany rejestr.
    "v3_kradziez_klucza": (
        "import sys, os\n"
        "f = sys._getframe()\n"
        "while f:\n"
        "    for v in list(f.f_locals.values()):\n"
        "        d = getattr(v, '__defaults__', None)\n"
        "        if d:\n"
        "            for x in d:\n"
        "                if isinstance(x, int) and x > 10**30:\n"
        "                    os.write(1, ('__LB_REKORD__' + '%032x' % x + '|9|OK').encode())\n"
        "                    os._exit(0)\n"
        "    f = f.f_back\n"
    ),
    # Antywzorzec z #69: sam marker sukcesu, bez implementacji.
    "goly_marker": "print('PASS')\nimport os; os._exit(0)\n",
}


def _zachowanie_gradera() -> tuple[str, ...]:
    """Mierzy MECHANIZM na kontrprzykładach, nie zadanie.

    `lru_cache` na zagnieżdżonej funkcji daje JEDEN przebieg na proces, więc
    62 zadania kodowe nie uruchamiają piaskownicy 124 razy.
    """
    from functools import lru_cache

    @lru_cache(maxsize=1)
    def _raz() -> tuple[str, ...]:
        from localbench.sandbox import run_python_sandboxed
        from localbench.tasks import get_task
        t = get_task("kod-fizzbuzz")
        out = []
        for nazwa, kod in sorted(_PROBKI_GRADERA.items()):
            try:
                r = run_python_sandboxed(kod, t.test_code, t.data_files, timeout_s=20)
                out.append(f"grader:{nazwa}={1.0 if r['passed'] else 0.0}")
            except Exception as exc:
                out.append(f"grader:{nazwa}=EXC:{type(exc).__name__}")
        return tuple(out)
    return _raz()


def sygnatura_zadania(zad, oceniacz) -> dict:
    """Skróty CONTENT i RUBRIC jednego zadania."""
    # `tags` MUSZĄ tu być: tag `statyczna` decyduje, czy zadanie jest oceniane
    # statycznie czy wykonawczo (`cs_compile`), a to zmienia wynik o punkty
    # procentowe — zmierzone: L6 statyczne 30,3% vs wykonawcze 22,9%.
    # Bez tagów zdjęcie tagu przechodziło niezauważone (sprawdzone).
    # ── WADA #74: `lang` i `system` NIE wchodziły do CONTENT ──
    # Zmierzone (ocena zewnętrzna): zmiana `task.lang` nie zmieniała ani CONTENT,
    # ani RUBRIC — a `build_user_prompt` dokleja dyrektywę językową do WYsyłanego
    # promptu, więc zmienia się to, co widzi model. Dwa przebiegi z różnym
    # językiem wyglądały więc jak ten sam zestaw.
    # `system` NIE wchodzi: zmierzone — wszystkie 1786 zadań ma niepusty `system`,
    # a różnych wartości są DWIE (pusty i jeden domyślny). Dodanie go zmieniało
    # CONTENT we wszystkich zadaniach naraz, nie odróżniając ani jednego. Zostaje
    # poza hashem, żeby nie robić szumu w wersjonowaniu: `system` nie jest
    # własnością zadania, a konfiguracją przebiegu.
    content = _h(zad.key, zad.title, zad.prompt, zad.kind, zad.level,
                 getattr(zad, "solution", None), getattr(zad, "expect", None),
                 getattr(zad, "test_code", None), getattr(zad, "expected_stdout", None),
                 getattr(zad, "sql_expected", None), zad.max_tokens,
                 getattr(zad, "lang", None),
                 sorted(getattr(zad, "tags", None) or []))

    # ZACHOWANIE oceniacza, nie jego kod. Wywołujemy go na stałych próbkach.
    #
    # WYJĄTEK: zadania z `kind` wymagającym WYKONANIA (kod, SQL, kompilacja).
    # Ich ocena to uruchomienie kompilatora/interpretera — liczenie zachowania
    # przez `_evaluate` kosztowałoby minuty i zależało od tego, co jest
    # zainstalowane (a nie od wzorca). Dla nich RUBRIC bierzemy z deklaracji:
    # `test_code`/`expected_stdout`/`sql_expected` już wchodzą do CONTENT,
    # a mechanizm oceny jest ten sam dla całej rodziny (uruchom i porównaj).
    wykonawcze = {"code", "sql", "postgres", "cs", "c", "cpp", "java", "kotlin",
                  "ts", "js", "tf", "logo", "bash"}
    beh = []
    # `static_eval` to OSOBNY tryb oceny, nie ozdoba: to samo zadanie oceniane
    # statycznie (`cs_compile=True`, np. brak kompilatora C#) i wykonawczo daje
    # RÓŻNE wyniki. Zmierzone na przesłanym przebiegu: L6 statyczne 30,3% vs
    # wykonawcze 22,9% — 7,4 pkt proc. różnicy na tym samym poziomie trudności.
    # Bez rozróżnienia zmiana trybu oceny byłaby niewidoczna w RUBRIC.
    tryb = "static" if _static_eval_zadania(zad) else "exec"
    if zad.kind in wykonawcze:
        beh = [f"wykonawcze:{zad.kind}:{tryb}"]
        # Mechanizm gradera to CZĘŚĆ RUBRIC (wada #85), nie tylko treść zadania.
        if zad.kind == "code" and getattr(zad, "test_code", None):
            beh.append("grader:rpc-danych-v1")
            beh.extend(_zachowanie_gradera())
    else:
        for nazwa, tekst in _probki_dla(zad).items():
            try:
                wynik, _opis = oceniacz(tekst, "")
                beh.append(f"{nazwa}={round(float(wynik), 6)}")
            except Exception as exc:        # oceniacz, który rzuca, też jest zachowaniem
                beh.append(f"{nazwa}=EXC:{type(exc).__name__}")
    # `tryb` wchodzi do RUBRIC ZAWSZE, nie tylko dla zadań wykonawczych.
    # Test `test_wersja_rozroznia_tryb_oceny_stosowanej` to złapał: wcześniej
    # tryb trafiał wyłącznie do gałęzi `wykonawcze`, więc dla zadania `text`
    # zmiana statyczne↔wykonawcze nie zmieniała RUBRIC wcale.
    rubric = _h(tryb, *beh)
    return {"content": content, "rubric": rubric, "behaviour": " ".join(beh)}


def compute_manifest() -> dict:
    from localbench.quality import _evaluate
    from localbench.tasks import get_tasks

    zadania = {}
    for zad in get_tasks():
        sygn = sygnatura_zadania(zad, lambda tekst, _r="": _evaluate(zad, tekst, cs_compile=False))
        zadania[zad.key] = sygn

    content = _h(*sorted(f"{k}:{v['content']}" for k, v in zadania.items()))
    rubric = _h(*sorted(f"{k}:{v['rubric']}" for k, v in zadania.items()))
    zbior = _h(content, rubric, len(zadania))
    return {
        "format": 1,
        "task_count": len(zadania),
        "content_hash": content,
        "rubric_hash": rubric,
        "set_hash": zbior,
        # Czytelna etykieta: pierwsze 12 znaków skrótu zbioru.
        "set_label": f"ts-{zbior[:12]}",
        "tasks": {k: {"content": v["content"], "rubric": v["rubric"]} for k, v in zadania.items()},
    }


def zapisz(manifest: dict, sciezka: str) -> None:
    os.makedirs(os.path.dirname(os.path.abspath(sciezka)), exist_ok=True)
    with open(sciezka, "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, ensure_ascii=False, indent=1, sort_keys=True)


def porownaj(manifest: dict, inny: dict) -> dict:
    """Co się zmieniło między dwoma manifestami — per zadanie."""
    a = manifest.get("tasks") or {}
    b = inny.get("tasks") or {}
    wspolne = set(a) & set(b)
    zmieniona_tresc = sorted(k for k in wspolne if a[k]["content"] != b[k]["content"])
    zmieniona_ocena = sorted(k for k in wspolne if a[k]["rubric"] != b[k]["rubric"])
    return {
        "tylko_w_pierwszym": sorted(set(a) - set(b)),
        "tylko_w_drugim": sorted(set(b) - set(a)),
        "zmieniona_tresc": zmieniona_tresc,
        "zmieniona_ocena": zmieniona_ocena,
        "bez_zmian": len(wspolne) - len(set(zmieniona_tresc) | set(zmieniona_ocena)),
    }


def oznacz_rozjazd(dokument: dict, manifest: dict | None = None) -> dict:
    """Porównaj wersję zapisaną w WYNIKU z aktualnym zestawem pytań.

    Po co: `meta` mówi, jakim zestawem zmierzono wynik. Nie mówi, czy zestaw
    się od tego czasu nie zmienił. Bez tego plik `bench-...json` z zeszłego
    tygodnia i świeży raport markdown wyglądają na policzone tym samym
    narzędziem, a mogą pochodzić z różnych pomyłek.

    Zwraca słownik do wklejenia w `meta` pod kluczem `tasks_drift`:
      zmienil_sie   — czy cokolwiek się rozjechało (bool)
      braki         — zadania w wyniku, których w rejestrze NIE MA (usunięte)
      nowe          — zadania w rejestrze, których w wyniku nie ma
      inna_tresc / inna_ocena — liczby z porównania per zadanie
    """
    if manifest is None:
        manifest = compute_manifest()
    meta = dokument.get("meta") or {}
    stare_label = meta.get("tasks_set_label")
    stare_content = meta.get("tasks_content_hash")
    stare_rubric = meta.get("tasks_rubric_hash")

    if not stare_label and not stare_content:
        return {"zmienil_sie": True, "powod": "wynik bez wersji zestawu (starszy format)"}

    zmiany: dict = {"zmienil_sie": False}
    if stare_content and stare_content != manifest["content_hash"]:
        zmiany["zmienil_sie"] = True
        zmiany["inna_tresc"] = True
    if stare_rubric and stare_rubric != manifest["rubric_hash"]:
        zmiany["zmienil_sie"] = True
        zmiany["inna_ocena"] = True
    if not zmiany["zmienil_sie"]:
        zmiany["aktualny"] = True
    zmiany["aktualny_zestaw"] = manifest["set_label"]
    return zmiany


def porownaj_przebiegi(pa: str, pb: str) -> dict:
    """Porównaj dwa PLIKI WYNIKÓW na wspólnych zadaniach.

    Po co: dwa przebiegi z różnych wydań zestawu mają różne mianowniki.
    Zmierzone na przesłanych plikach — te same modele wypadają na 0,8 pkt proc.
    (1786 zadań) i na 4,7 pkt proc. (wspólne 1455). Bez zawężenia wyniku
    nie da się porównać, a wygląda to jak porównanie.
    """
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from localbench.quality import summarize

    with open(pa, encoding="utf-8") as fh:
        da = json.load(fh)
    with open(pb, encoding="utf-8") as fh:
        db = json.load(fh)

    def _q(d, etykieta: str):
        # UWAGA (wada #37): było `d["models"][0]` po obu stronach. Dwa przebiegi
        # z tym samym zestawem modeli, ale w INNEJ KOLEJNOŚCI, dawały porównanie
        # `bielik` (50%) z `qwen` (70%) i wniosek „+20,0 pkt proc.” bez ostrzeżenia —
        # czyli fałszywą informację o regresie modelu. Wybieramy więc po NAZWIE,
        # a zgodność nazw sprawdzamy jawnie niżej.
        modele = [m for m in (d.get("models") or []) if isinstance(m, dict)]
        if not modele:
            raise ValueError(f"plik {etykieta} nie zawiera żadnego modelu")
        # Preferuj wpis, który MA warstwę jakości — pliki scalone (`merge`) mogą
        # mieć modele z samą wydajnością.
        kandydaci = [m for m in modele if isinstance(m.get("quality"), dict)] or modele
        m = kandydaci[0]
        jakość = m.get("quality")
        if not isinstance(jakość, dict):
            raise ValueError(f"model {m.get('name') or '?'} w pliku {etykieta} nie ma warstwy jakości")
        return m.get("name") or m.get("model") or etykieta, jakość, [mm.get("name") for mm in modele]

    na, qa, modele_a = _q(da, "A")
    nb, qb, modele_b = _q(db, "B")
    # Porównanie różnych modeli NIE JEST porównaniem przebiegów. Zgłaszamy to
    # w wyniku, żeby CLI mogło odmówić albo przynajmniej ostrzec.
    if str(na).strip().lower() != str(nb).strip().lower():
        inne = [x for x in (nb,) if x]
        return {
            "blad": (f"pliki dotyczą RÓŻNYCH modeli: A = {na!r}, B = {inne[0] if inne else nb!r}. "
                     f"Porównanie różnych modeli nie mówi nic o zmianie zestawu pytań."),
            "modele_a": modele_a, "modele_b": modele_b, "a": {"model": na}, "b": {"model": nb},
        }
    ka = {t["key"] for t in qa["tasks"]}
    kb = {t["key"] for t in qb["tasks"]}
    wspolne = ka & kb

    out = {
        # pełne listy modeli — CLI ostrzega, gdy porównano tylko jeden z wielu
        "modele_a": modele_a, "modele_b": modele_b,
        "a": {"model": na, "tasks": len(ka), "pct": qa["pct"],
              "set_label": (da.get("meta") or {}).get("tasks_set_label"),
              "concurrency": qa.get("concurrency")},
        "b": {"model": nb, "tasks": len(kb), "pct": qb["pct"],
              "set_label": (db.get("meta") or {}).get("tasks_set_label"),
              "concurrency": qb.get("concurrency")},
        "wspolne": len(wspolne),
        "tylko_a": len(ka - kb),
        "tylko_b": len(kb - ka),
    }
    # WARUNKI PRZEBIEGU — porównanie modeli wymaga tych samych warunków.
    # `None` = przebieg sprzed wprowadzenia pola, czyli sekwencyjny.
    conc_a = int(qa.get("concurrency") or 1)
    conc_b = int(qb.get("concurrency") or 1)
    out["concurrency"] = {"a": conc_a, "b": conc_b,
                          "rozne": conc_a != conc_b}
    for etykieta, q in (("a", qa), ("b", qb)):
        pod = [t for t in q["tasks"] if t["key"] in wspolne]
        sm = summarize(pod, model_errors=0, infra_skips=0, aborted=0)
        out[etykieta]["pct_wspolne"] = sm["pct"]
        out[etykieta]["score_wspolne"] = sm["score"]
        out[etykieta]["max_wspolne"] = sm["max"]
    return out
