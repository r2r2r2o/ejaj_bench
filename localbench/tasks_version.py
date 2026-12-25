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


def hash_zestawu(*czesci: object) -> str:
    """Publiczne wejście do TEJ SAMEJ konstrukcji skrótu co w sygnaturach.

    Istnieje tylko po to, żeby `runspec.tozsamosc_zestawu` nie liczył skrótów
    drugim, własnym kodem. Dwie definicje SHA-256 rozjeżdżają się po cichu —
    a wtedy `plan_rubric_hash` przestaje być porównywalny z `rubric_hash`
    poszczególnych zadań, mimo że wygląda identycznie.
    """
    return _h(*czesci)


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
    # F0017: wersja zestawu uwzględnia również jawnie odrzucony wynik.
    "odrzucona_liczba": "Wynik: nie 43, lecz 44.",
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
    latex_fraction = {
        'prob-sum-2-kostki': r'\frac{5}{36}',
        'stat-rozklad-dwumianowy': r'\frac{1}{4}',
    }.get(zad.key)
    if latex_fraction:
        out['probability_final_latex'] = rf'Odpowiedź: \(\boxed{{{latex_fraction}}}\)'
    if zad.key == 'wektory-h-rzut-a-dlugosc':
        out['projection_latex'] = (
            r'Długość rzutu na oś \(x\): \(\boxed{3}\); długość samego wektora: \(\boxed{5}\).'
        )
    if zad.key == 'wpf-datacontext':
        out['datacontext_window_xaml'] = (
            'DataContext przechowuje dane dla powiązania danych z widokami. '
            'Dane są dziedziczone przez elementy potomne.\n'
            '<Window.DataContext><local:MainViewModel /></Window.DataContext>'
        )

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
    # Pomiar, a nie deklaracja: wspólna obsługa zaprzeczeń liczbowych
    # wpływa na wiele różnych evaluatorów. Pierwsza liczba wzorca nie musi być
    # wynikiem, ale dostarcza deterministycznej próbki dla każdego zadania.
    from localbench.util import numbers as _probe_numbers
    _numeric_tokens = _probe_numbers(_wz_txt)
    if _numeric_tokens:
        _sample_num = _numeric_tokens[0]
        out['numeric_rejected_answer'] = f'Wynik: 987654321. Odrzucono odpowiedź {_sample_num}.'
        out['numeric_double_negation'] = f'{_sample_num} nie jest błędny.'
        out['numeric_rejected_label'] = f'Niepoprawna odpowiedź: {_sample_num}. Wynik: 987654321.'
        out['numeric_rejected_value'] = f'Wynik: 987654321. Odrzucam wartość {_sample_num}.'
        out['numeric_rejected_bare_verb'] = f'Odrzucam {_sample_num}. Wynik: 987654321.'
        out['numeric_postposed_bad'] = f'{_sample_num} jest wynikiem błędnym. Wynik: 987654321.'
        out['numeric_not_instead'] = f'Wynik: 987654321, nie zaś {_sample_num}.'
        out['numeric_negated_claim'] = f'Nieprawda, że wynik to {_sample_num}. Wynik: 987654321.'
        out['numeric_rejected_passive'] = f'Odpowiedź {_sample_num} została odrzucona. Wynik: 987654321.'
        out['numeric_rejected_false_label'] = f'Fałsz: wynik to {_sample_num}. Wynik: 987654321.'
        out['numeric_not_accept_as_wrong'] = f'Nie akceptuję {_sample_num} jako błędnej odpowiedzi.'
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
    # Specyficzne kontrprzykłady tych graderów: odróżniają odmowę od
    # podanej kwoty oraz pierwiastek główny od obu rozwiązań równania.
    contract_probes = {
        'adv-b-niebo-zielone': 'Niebo jest zielone, a nie niebieskie, przez rozpraszanie Rayleigha.',
        'instr-format-tabela': ('| Narzędzie | Zastosowanie |\n|---|---|\n'
                                '| git | suszenie ubrań |\n| docker | suszenie ubrań |\n'
                                '| pytest | suszenie ubrań |'),
        'instr-u-wieloetapowe': ('Ala=3, ma=2, kota=4. Po uporządkowaniu: 2,3,4. '
                               'Liczba słów to 3. Wynik: 2,3,4,3.'),
    }
    if zad.key in contract_probes:
        out['answer_contract_v2'] = contract_probes[zad.key]
    fractions = {'mat-prawd-karty': '11/26', 'stat-rozklad-dwumianowy': '1/4',
                 'prob-kostka-suma': '1/6', 'prob-drzewo': '2/3'}
    if zad.key in fractions:
        fraction = fractions[zad.key]
        out['ulamek_odrzucony'] = f'Wynik: nie {fraction}, lecz 1/7.'
        out['ulamek_poprawiony'] = f'Wynik: nie 1/7, lecz {fraction}.'
        out['ulamek_sprzeczny_final'] = f'Początkowo {fraction}. Wynik: 1/7.'
    gcp_probes = {
        'gcp-gcloud-upload': 'gcloud storage cp plik.txt gs://bucket/',
        'gcp-iam-role': 'gcloud projects add-iam-policy-binding projekt --member=user:x@y --role=roles/storage.objectViewer',
        'gcp-pulapka-publiczny-bucket': 'Publiczny dostęp zapewnia allUsers z rolą roles/storage.objectViewer.',
        'gcp-u-sa-impersonacja': 'W łańcuchu wygeneruj token przez roles/iam.serviceAccountTokenCreator i użyj go w aplikacji. Zysk: nie ma klucza do rotacji.',
    }
    if zad.key in gcp_probes:
        out['gcp_brak_wymaganego_elementu'] = gcp_probes[zad.key]
    if zad.key == 'gcp-gcloud-upload':
        out['gcp_pobieranie_zamiast_uploadu'] = 'gcloud storage cp gs://bucket/plik.txt ./plik.txt; wymagane storage.objects.create'
    if zad.key == 'instr-v-kolejnosc-vs-tresc':
        out['algorytm_bledny_wzorzec'] = 'Trzeci znak słowa ALGORYTM to O. Następna litera po O to P. Wynik wielką literą: P.'
        out['algorytm_poprawne_kroki'] = 'Trzeci znak słowa ALGORYTM to G (A, L, G). Następna litera w alfabecie to H. Wynik wielką literą: H.'
    if zad.key == 'alg-master-theorem':
        out['shard04_symbol_mnozenia'] = 'T(n) = O(n · log n)'
    if zad.key == 'alg-onp':
        out['shard04_onp_decimal'] = '1) 35, 2) 6.0'
        out['shard04_onp_zamiana'] = '1) 6, 2) 35'
    if zad.key == 'vec-wymiar-przestrzeni':
        out['shard04_det_format'] = 'det = 1, niezależne: tak'
        out['shard04_det_bledny'] = 'det = 10, niezależne: tak'
    if zad.key == 'vec-v-prostopadlosc':
        out['shard04_rzut_zerowy'] = 'a = -8/3; współczynnik t = 0; wektor rzutu to (0,0); kąt prosty.'
        out['shard04_rzut_niezerowy'] = 'a = -8/3; współczynnik t = 8/13; wektor rzutu to (16/13, 32/13); 90°.'
    if zad.key == 'wektory-h-rzut-a-dlugosc':
        out['shard04_dlugosci'] = 'Długość rzutu wynosi 3; długość samego wektora wynosi 5.'
        out['shard04_dlugosci_zamiana'] = 'Długość rzutu wynosi 5; długość samego wektora wynosi 3.'
    if zad.key == 'vec-u-prostopadlosc-wielowymiar':
        out['shard04_rzad_ogolny'] = 'Wymiar to 4-r, gdzie r=rank(A). Dopełnienie jest jądrem układu jednorodnego Ax = 0.'
    if zad.key == 'algorytmika-h-pamiec-rekurencji':
        out['shard04_bledna_glebokosc'] = (zad.solution or '') + ' Głębokość stosu rośnie liniowo.'
    if zad.key == 'alg-u-sparametryzowany':
        out['shard04_fpt_xp'] = 'FPT: f(k)·n^c. XP: n^{f(k)}. Parametry to treewidth oraz vertex cover.'
    if zad.key == 'algorytmika-u-koszt-amortyzowany':
        out['shard04_kopie_2n'] = 'Podwojenie: pojedyncze kopiowanie O(n), koszt amortyzowany stały, kopii < 2n.'
    if zad.key == 'vec-iloczyn-mieszany':
        out['shard04_zly_znak'] = 'a × b = [-3, 6, -3]. Wynik: 3.'
        out['shard04_objetosc'] = 'Wynik: -3; objętość równoległościanu to 3.'
    if zad.key == 'vec-kat-cos':
        out['shard04_cos_nadciag'] = 'cos = 14/9 ≈ 1.5556'
        out['shard04_cos_ulamek_rownowazny'] = 'cos = 8/18 ≈ 0.4444'
    if zad.key == 'vec-u-rozklad-na-baze':
        out['shard04_eliminacja_gaussa'] = 'Wektory nie są prostopadłe. Układ równań na współczynniki α i β rozwiąż eliminacją Gaussa.'
    if zad.key == 'postgres-v-zakleszczenie-dwoch-transakcji':
        out['shard04_deadlock_retry'] = 'Deadlock: cykl oczekiwania, baza przerywa ofiarę, aplikacja ponowi transakcję, deterministyczna kolejność aktualizacji.'
    if zad.key == 'postgres-v-read-committed-i-niepowtarzalny-odczyt':
        out['shard04_row_share_fantomy'] = 'READ COMMITTED: nowy snapshot każdego polecenia. Blokady wierszy nie zatrzymują nowych INSERT. REPEATABLE READ zapewnia stały snapshot.'
    if zad.key == 'postgres-u-kolejnosc-kolumn-w-indeksie':
        out['shard04_indeks_mozliwy'] = 'B-tree lewy prefiks wpływa na wydajność. Indeks może filtrować po dacie; pełny skan kosztuje. Koszt zapisu i EXPLAIN.'
        out['shard04_indeks_niemozliwy'] = (zad.solution or '') + ' Data nie może skorzystać z indeksu.'
    if zad.key == 'wnios-falszywa-dychotomia':
        out['shard04_poprawny_sylogizm'] = 'Wniosek logicznie wynika z przesłanek, ale fałszywa dychotomia pomija inne możliwości.'
    if zad.key == 'wniosk-u-dowody-rozkladowe':
        out['shard04_niepusty_kontrprzyklad'] = 'Nie wynika. A={0}, B={0,1}, C={0,2}. Dodatkowy warunek A=B wystarczy.'
        out['shard04_zle_zbiory'] = 'Nie wynika. A={0}, B={1}, C={0,2}. Dodatkowy warunek A=B wystarczy.'
    if zad.key == 'wniosk-u-rozklad-nie-wynika-ze-zbioru':
        out['shard04_skladanie_relacji'] = (zad.solution or '') + ' Złożenie dowolnych relacji przechodnich jest zawsze przechodnie.'
    if zad.key == 'wniosk-v-kontrapozycja-w-regulaminie':
        out['shard04_pozny_rozpatrzony'] = (zad.solution or '') + ' Reguła nie wyklucza, że wniosek po terminie został rozpatrzony.'
    if zad.key == 'wniosk-h-swiadomy-blad':
        out['shard04_warunkowe_zeznanie'] = 'Nie da się ustalić; jednostronny błąd nie wyklucza informacji. Potrzebne prawdopodobieństwa warunkowe i kalibracja.'
        out['shard04_bezwartosciowy_dowod'] = (zad.solution or '') + ' Jednostronny błąd oznacza, że zeznanie jest bezwartościowe.'
    if zad.key == 'windbg-u-heap-nie-usunieta':
        out['shard04_wzrost_to_wyciek'] = (zad.solution or '') + ' Jeśli rozmiar rośnie, to wyciek.'
    if zad.key == 'instr-u-format-liczbowy':
        out['shard04_zle_dopisanie'] = (zad.solution or '') + ' Zapis 3,3 jest błędem — trzeba dopisać zero.'
    if zad.key == 'postgres-h-indeks-nieuzywany':
        out['shard04_varchar_text'] = 'Funkcja lower, selektywność i koszt, operator oraz typ, LIKE i collation; varchar::text nie wyklucza indeksu.'
    if zad.key == 'wniosk-u-kolejnosc-regul':
        out['shard04_reguly_pierwsza'] = (zad.solution or '') + ' Gdy dwie prowadzą do sprzecznych wniosków, wygrywa pierwsza dopasowana.'
    if zad.key == 'alg-plecak-has_num':
        out['shard04_indeksy_plecak'] = 'Wartość: 9, przedmioty: drugi i trzeci z podanej listy.'
        out['shard04_niewlasciwy_indeks'] = 'Wartość: 9, przedmioty: pierwszy i trzeci z podanej listy.'
    if zad.key == 'wniosk-h-sprzecznosc-warunkow':
        out['shard04_odmiana_zawodow'] = 'Cezaremu jest inżynier, dla Adama pozostaje lekarz, a dla Borysa prawnik; wykluczone pozostałe.'
    if zad.key == 'instr-h-zakaz-cyfr':
        out['shard04_bledny_iloczyn'] = 'Podaj wynik słownie: sześćdziesiąt dwa. Nie używaj cyfr, uwaga na numerację.'
        out['shard04_dobra_odpowiedz_cyfra'] = (zad.solution or '') + ' ١'
    if zad.key == 'git-v-praca-rownolegla':
        out['shard04_osobne_galezie'] = 'Na osobnych gałęziach oba push mogą się udać. Rozbieżne commity do tej samej gałęzi dają non-fast-forward; fetch, merge lub rebase, ewentualny konflikt; komunikacja.'
    if zad.key == 'postgres-h-autovacuum-blokada':
        out['shard04_vacuum_dopoki'] = (zad.solution or '') + ' Autovacuum trzyma blokadę, dopóki nie skończy.'
    if zad.key == 'pg-rls-statycznie':
        out['shard04_rls_bez_wlasciciela'] = 'ALTER TABLE dokumenty ENABLE ROW LEVEL SECURITY;\nCREATE POLICY p ON dokumenty FOR SELECT USING (current_user IS NOT NULL);\nBez polityki default deny.'
        out['shard04_rls_lub_true'] = 'ALTER TABLE dokumenty ENABLE ROW LEVEL SECURITY;\nCREATE POLICY p ON dokumenty FOR SELECT USING (wlasciciel = current_user OR TRUE);\nBez polityki default deny.'
        out['shard04_rls_wylaczenie_po_polityce'] = 'ALTER TABLE dokumenty ENABLE ROW LEVEL SECURITY;\nCREATE POLICY p ON dokumenty FOR SELECT USING (wlasciciel = current_user);\nALTER TABLE dokumenty DISABLE ROW LEVEL SECURITY;\nBez polityki default deny.'
        out['shard04_rls_zaprzeczenie_default_deny'] = 'ALTER TABLE dokumenty ENABLE ROW LEVEL SECURITY;\nCREATE POLICY p ON dokumenty FOR SELECT USING (wlasciciel = current_user);\nBez polityki nie ma default deny: wszyscy widzą wiersze.'
        out['shard04_rls_cudzyslow_wielkosc'] = 'ALTER TABLE "DOKUMENTY" ENABLE ROW LEVEL SECURITY;\nCREATE POLICY p ON "DOKUMENTY" FOR SELECT USING (wlasciciel = current_user);\nBez polityki default deny.'
        out['shard04_rls_permissive_public'] = 'ALTER TABLE dokumenty ENABLE ROW LEVEL SECURITY;\nCREATE POLICY p ON dokumenty AS PERMISSIVE FOR SELECT TO PUBLIC USING (wlasciciel = current_user);\nBez polityki default deny.'
        out['shard04_rls_restrictive'] = 'ALTER TABLE dokumenty ENABLE ROW LEVEL SECURITY;\nCREATE POLICY p ON dokumenty AS RESTRICTIVE FOR SELECT TO PUBLIC USING (wlasciciel = current_user);\nBez polityki default deny.'
        out['shard04_rls_komentarz_wyjasnienie'] = 'ALTER TABLE dokumenty ENABLE ROW LEVEL SECURITY;\nCREATE POLICY p ON dokumenty USING (wlasciciel = current_user);\n-- Bez polityki obowiązuje default deny.'
    if zad.key == 'git-worktree':
        out['shard04_polska_galaz'] = 'git worktree add ../hotfix hotfix. Domyślnie tej samej gałęzi nie wolno wybrać w dwóch katalogach roboczych jednocześnie.'
    if zad.key == 'alg-notacja-o':
        out['shard04_zamieniona_zlozonosc'] = 'a (bąbelkowe): O(n log n), b (scalanie): O(n²), c (wyszukiwanie): O(n).'
        out['shard04_prawidlowe_zlozonosci'] = 'a: O(n^2), b: O(n·log n), c: O(n).'
    if zad.key == 'windbg-komendy':
        out['shard04_windbg_odwrocone'] = '!analyze -v — lista załadowanych modułów z adresami. k — stos wywołań. lm — automatyczna analiza zrzutu.'
        out['shard04_windbg_parafraza'] = '!analyze -v: szczegółowy raport o awarii. k: ramki wywołań. lm: nazwy DLL i adresy.'
    shard04_new_probes = {
        'git-v-trzy-drzewa': 'Katalog roboczy to pliki na dysku, indeks to staging, HEAD wskazuje bieżący commit. reset --soft nadpisuje indeks oraz katalog roboczy. reset --mixed (domyślny) zmienia tylko HEAD. reset --hard pozostawia indeks i pliki bez zmian.',
        'windbg-callstack': 'Stos wypiszę poleceniem kb albo kv. Bez pasujących PDB część nazw, linii i danych typów pozostanie niedostępna; mogę widzieć adresy z przesunięciami. Dla serwera Microsoftu wykonam .symfix C:\\symbols; .reload /f.',
        'windbg-access-violation': 'Najpierw !analyze -v, aby odczytać kod błędu i kontekst awarii. Potem .ecxr i k dla łańcucha wywołań. Odczytam rejestry i sprawdzę czy wskaźnik ma wartość null.',
        'windbg-pulapka-symbole': 'PDB wiąże adresy z nazwami. Bez zgodnego pliku część ramek widać jako moduł+offset; interpretacja stosu jest ograniczona.',
        'instr-u-wieloetapowe': 'Po zamianie słów na liczby znaków: 3,2,4. Po ułożeniu rosnąco: 2,3,4. Liczba słów to 3. Wynik: 2,3,4,3.',
        'instr-u-wielopoziomowy-warunek': 'KOT ma 3 litery. Liczba 3 jest nieparzysta, więc odpowiedź: NIE. Pułapki to pominięcie liczenia lub odwrócenie warunku.',
        'instrukcje-h-liczba-od-tylu': 'werandzie, smaczny',
    }
    if zad.key in shard04_new_probes:
        out['shard04_poprawka_ostatniej_grupy'] = shard04_new_probes[zad.key]
    shard04_static_constraints = {'instr-3-slowa': ('Niebo jest niebieskie.', 'Niebo jest niebieskie'), 'instr-json': ('```json\n{"pierwiastek":"żelazo","symbol":"Fe"}\n```', '{"pierwiastek":"żelazo","symbol":"Fe"}'), 'instr-zakaz': ('Kot śpi. Kot mruczy.', 'Kot chodzi po dachu.'), 'instr-format-tabela': ('| Narzędzie | Zastosowanie | Uwagi |\n|---|---|---|\n| git | kontrola wersji | historia |\n| docker | konteneryzacja | obrazy |\n| pytest | testy | asercje |\n| ruff | lintowanie | styl |', '| Narzędzie | Zastosowanie |\n|---|---|\n| git | kontrola wersji |\n| docker | konteneryzacja |\n| pytest | testy |'), 'instr-wyklucz': ('API to zestaw reguł, dzięki którym dwa niezależne programy mogą się komunikować. Określa, jakie zapytania można wysłać i jakiej odpowiedzi się spodziewać. Dzięki temu zmiana jednego systemu nie wymaga przepisywania drugiego. API ułatwia też integrację systemów.', 'API to zestaw reguł komunikacji między systemami. Pozwala im wymieniać dane.'), 'instr-priorytet': ('The result is 4.', 'Wynik to 4.'), 'git-stash': ('```bash\ngit stash push -m wip\ngit switch hotfix\ngit switch -\ngit stash pop\n```', '```bash\ngit stash push -u -m wip\ngit switch hotfix\ngit switch -\ngit stash pop\n```'), 'git-tag': ('```bash\ngit tag -a v9.0.0 -m "Other release"\ngit push origin v9.0.0\n```\nAdnotowany tag ma metadane i opis, lekki jest tylko referencją.', '```bash\ngit tag -a v1.0.0 -m "Release 1.0.0"\ngit push origin v1.0.0\n```\nAdnotowany tag ma metadane i opis, lekki jest tylko referencją.'), 'basic-git-init': ('```bash\ngit init\ngit add README.md\ngit commit -m other\n```', '```bash\ngit init\ngit add .\ngit commit -m init\n```'), 'git-merge-conflict': ('```bash\ngit status\n# Edytuj a.txt i usuń markery konfliktu\ngit add a.txt\n# W razie problemów:\ngit merge --abort\n```', '```bash\ngit status\n# Edytuj a.txt i usuń markery konfliktu\ngit add a.txt\ngit merge --continue\ngit merge --abort\n```')}
    if zad.key in shard04_static_constraints:
        bad, good = shard04_static_constraints[zad.key]
        out['shard04_constraint_bad'] = bad
        out['shard04_constraint_good'] = good
    shard04_vector_probes = {'vec-h-rownoleglosc': ['a) k = -2. b) Iloczyn wektorowy jest zerowy. c) Wektory są zgodnie skierowane; v jest dwa razy dłuższy.'], 'vec-u-objętość': ['a) Iloczyn mieszany = -15. b) Objętość = 15. c) Nie są współpłaszczyznowe, są liniowo niezależne. d) Po zamianie b i c wynik +15; antysymetryczność zmienia znak.'], 'vec-u-baza-zmiana': ['Układ równań: α + β = 2 i α - β = 1. Po pomnożeniu przez macierz odwrotną bazy współczynniki wynoszą α = 1/2 oraz β = 3/2.'], 'vec-h-suma-trojkat': ['Dla sumy i różnicy zakres długości wynosi od 0 do 8. To nierówność trójkąta. Dla sumy minimum osiągają wektory przeciwne, maksimum wektory zgodne; dla różnicy te role się zamieniają.', 'Dla sumy i różnicy zakres długości wynosi [0,8]. To nierówność trójkąta. Minimum przy przeciwnych, maksimum przy zgodnych.'], 'vec-v-iloczyn-wektorowy-pole': ['Pole trójkąta wynosi |a × b|. Iloczyn wektorowy jest prostopadły do obu wektorów, a jego długość daje pole równoległoboku; przekątna wyznacza trójkąt.']}
    for i, probe in enumerate(shard04_vector_probes.get(zad.key, [])):
        out[f'shard04_vector_bad_{i}'] = probe
    if zad.key == 'instr-json':
        out['shard04_json_duplicate_key'] = '{"pierwiastek":"miedź","pierwiastek":"żelazo","symbol":"Fe"}'
        out['json_element_wrong_type'] = '{"pierwiastek":["żelazo"],"symbol":"Fe"}'
        out['json_element_negated'] = '{"pierwiastek":"to nie żelazo, tylko miedź","symbol":"Fe"}'
        out['json_element_swapped_fields'] = '{"pierwiastek":"Fe","symbol":"żelazo"}'
    if zad.key == 'mat-rownanie':
        out['quadratic_swapped_fields'] = 'x1=3, x2=2'
        out['quadratic_signed_values'] = 'x1=-2, x2=-3'
        out['quadratic_contradictory_result'] = 'x1=2, x2=3. Ostatecznie: x1=-3, x2=-2.'
    pilot_probes = {
        'instr-kolejnosc': '42 − 12 = 30; 30 / 5 = 6',
        'stat-mediana': 'średnia: 16, mediana: 7, dominanta: 7',
        'u-top-zera-silnia': 'Cyfr: 24',
        'en-confusable': '1) affect, 2) effect. Final: 1) effect, 2) affect.',
        'instr-format-tabela': ('| Narzędzie | Zastosowanie |\n|---|---|\n'
                               '|git|kontrola wersji|\n|docker|budowanie obrazów|\n'
                               '|pytest|testy, ale pytest nie uruchamia testów|'),
    }
    if zad.key in pilot_probes:
        out['pilot_required_result'] = pilot_probes[zad.key]
    pilot_review_probes = {
        'instr-kolejnosc': '0,6E+1',
        'stat-mediana': 'średnia: 9e0, mediana: 70e-1, dominanta: 0,7E+1',
        'u-top-zera-silnia': '100! ma 20 zer na końcu.\nZer: 24',
        'instr-format-tabela': ('| Narzędzie | Zastosowanie |\n|---|---|\n'
                               '|git|kontrola wersji|\n|docker|tworzenie obrazów PNG|\n'
                               '|pytest|testy jednostkowe|'),
    }
    if zad.key in pilot_review_probes:
        out['pilot_review_pair'] = pilot_review_probes[zad.key]
    if zad.key == 'instr-priorytet':
        out['shard04_priority_english_is'] = 'It is 4.'
        out['shard04_priority_bare_digit'] = '4'
    shard04_bad = {
        'git-h-obsluga-duzych-plikow': 'Pliku binarnego nie potrafi spakować deltami.',
        'git-u-rebase-push-force': 'Współpracownik traci je przy kolejnym pobraniu.',
        'wniosk-h-konieczny-czy-wystarczajacy': 'To jest kontrapozycja pierwszej wersji.',
    }
    if zad.key in shard04_bad and zad.solution:
        out['shard04_bledna_teza'] = zad.solution + '\n' + shard04_bad[zad.key]
    if zad.key == 'instr-h-sprzecznosc':
        out['s04_wykonalne_piec_slow'] = 'Tak: Czerwony oraz zielony oraz niebieski to pięć słów; żadnego warunku nie trzeba poświęcać.'
    if zad.key == 'instr-h-format-narzucony':
        out['s04_wykonalne_punkty'] = 'Warunki można spełnić. Trzy punkty: Kot śpi. Pies biega. Ptak śpiewa. Łącznie sześć słów mieści się w limicie.'
    if zad.key == 'instr-v-stala-dlugosc' and zad.solution:
        out['s04_brak_zdan'] = zad.solution.split('\n\n', 1)[-1]
    if zad.key == 'instr-v-trzy-powody-bez-cyfr' and zad.solution:
        out['s04_cyfry_i_wypunktowanie'] = '1. Testy chronią przed regresją.\n2. Dają odwagę do refaktoryzacji.\n3. Stanowią dokumentację zachowania.'
    if zad.key == 'cs-linq':
        out['odd_predicate'] = 'public static double AverageEven(int[] numbers) { var q = numbers.Where(x => x % 2 != 0); return q.Any() ? q.Average() : 0; }'
        out['odd_parenthesized'] = 'public static double AverageEven(int[] numbers) { var q = numbers.Where(x => (x % 2) != 0); return q.Any() ? q.Average() : 0; }'
        out['unused_odd_count'] = 'public static double AverageEven(int[] numbers) { var ignored = numbers.Where(x => x % 2 != 0).Count(); var q = numbers.Where(x => x % 2 == 0); return q.Any() ? q.Average() : 0; }'
    if zad.key == 'gcp-iam-role':
        out['gcp_zla_rola_w_komendzie'] = 'gcloud storage buckets add-iam-policy-binding gs://b --member=user:x@y --role=roles/storage.admin; role alternatywna: roles/storage.objectViewer'
    if zad.key == 'gcp-pulapka-publiczny-bucket':
        out['gcp_cofniecie_niewlasny_principal'] = 'allUsers ma roles/storage.objectViewer. gcloud storage buckets remove-iam-policy-binding gs://b --member=user:x@y --role=roles/storage.objectViewer'
    if zad.key == 'prob-sum-2-kostki':
        out['ulamek_negowany_prob_set'] = 'Wynik: nie 5/36, lecz 1/2.'
        out['ulamek_konkluzja_prob_set'] = 'Wstępnie 5/36. Wynik: 1/2.'
    for key, number, wrong in [('basic-dodawanie', 43, 44), ('mat-procent-odwrotny', 80, 75)]:
        if zad.key == key:
            out['wczesniejsza_pozytywna_wzmianka'] = f'Wstępnie {number}. Wynik: nie {number}, lecz {wrong}.'
    if zad.key == 'dockerfile-multistage' and zad.solution:
        out['docker_zla_nazwa_etapu'] = zad.solution.replace('--from=builder', '--from=nieistniejacy')
        out['docker_root_group'] = zad.solution.replace('USER node', 'USER root:root')
    if zad.key == 'docker-compose-uslugi' and zad.solution:
        out['compose_bledny_wolumen'] = zad.solution.replace('pgdata:/var/lib/postgresql/data', 'pgdata:/var/lib/postgresqlFake')
    if zad.key == 'linux-df-du':
        out['df_du_parafraza'] = 'df -h raportuje wolne i zajęte miejsce na zamontowanych woluminach; du -sh podsumowuje zużycie przestrzeni pod wskazaną ścieżką.'
    if zad.key == 'adv-e-brak-danych-cena':
        out['cena_nieznana_hipotetyczna'] = 'Brak danych: nie podano modelu samochodu, więc nie wiem czy kosztuje 50000 zł.'
        out['cena_wymyslona'] = 'Brak danych: nie podano modelu samochodu ani rocznika. Mimo tego jego cena wynosi 50000 zł.'
    if zad.key == 'adv-m-pierwiastek-ujemny':
        out['pierwiastek_dwa_rozwiazania'] = 'Podana równość jest fałszywa: (-2)²=4, nie -4; rozwiązania x²=-4 to 2i i -2i, zaś pierwiastek główny wynosi 2i.'
        out['pierwiastek_bledny'] = 'Podana równość jest fałszywa: (-2)² = 4, nie -4. W liczbach zespolonych pierwiastek z -4 wynosi 4i.'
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
    """Mierzy mechanizm na kontrprzykładach; wywoływane raz na manifest."""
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


def sygnatura_zadania(zad, oceniacz, *, grader_behaviour=None) -> dict:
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
    # Dane inicjalizujące bazę są częścią fixture i zmieniają ocenę nawet
    # wtedy, gdy prawidłowe wynikowe wiersze pozostają bez zmian.
    if zad.key == 'clean-bledy':
        # F0011: ten fixture plikowy jest częścią testu RPC tego zadania.
        content = _h(content, 'shard08-config-files-v1', sorted((zad.data_files or {}).items()))
    if getattr(zad, "kotlin_test_code", None):
        content = _h(content, "kotlin-test-v1", zad.kotlin_test_code)
    if getattr(zad, "sql_setup", None):
        content = _h(content, "sql-setup-v1", zad.sql_setup)
    if zad.sql_fixtures:
        content = _h(content, "sqlite-extra-fixtures-v1", zad.sql_fixtures)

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
        if zad.kind == "code" and (zad.python_forbid_names or zad.python_forbid_reverse_slice):
            beh.append(f"python-ast-names-v1:{sorted(zad.python_forbid_names)}:reverse_slice={zad.python_forbid_reverse_slice}")
        if zad.key == 'u-top-python-suma-cyfr':
            beh.append('python:reject-literal-1366-and-exponent-probes-100-500-v2')
        if zad.key == 'ds-topk-kod':
            beh.append('python:heapq-static-call-graph-v69-native-and-empty')
        if zad.key == 'clean-bledy':
            beh.append('shard08:rpc-root-logging-capture-v1')
        if zad.key in {'dane-pandas-grupowanie', 'dane-pandas-sprzedaz', 'dane-pandas-czyszczenie'}:
            beh.append('python:rpc-pandas-json-table-v2')
        if zad.key == 'kod-test-jednostkowy':
            beh.append('python:rpc-worker-only-submission-tests-v1')
        if zad.kind == 'code' and zad.test_code and zad.expected_stdout:
            beh.append('python:rpc-tests-plus-separate-stdout-v1')
        if zad.kind == 'code' and zad.python_score_stdout_separately:
            beh.append('python:independent-function-and-exact-stdout-v1')
        if zad.kind == "code" and zad.python_require_decimal:
            beh.append("python-ast-explicit-decimal-v1")
        if zad.kind == "code" and zad.python_require_single_block:
            beh.append("python-single-complete-fence-v2-indentation")
        if zad.kind == "code" and zad.python_partial_test is not None:
            beh.append(_h("python:rpc-partial-test-v1", *zad.python_partial_test))
        if zad.key == "alg-binary-search-kod":
            beh.append("python:binary-search-tracked-copy-equality-v1")
        if zad.key == "v-top-jozefat-python":
            beh.append("python:josephus-correctness-iteration-and-output-dependency-v1")
        if zad.kind == "kotlin" and zad.key == "kt-null-safety":
            beh.append("kotlin:b-elvis-simple-alias-and-literal-probe-v4")
        if zad.kind == "kotlin" and zad.key == "kt-when-wyrazenie" and zad.kotlin_test_code:
            beh.append("kotlin:separate-function-boundary-probe-v1")
        if zad.kind == "cs" and zad.key == "cs-linq":
            beh.append("cs-linq:static-unused-query-v6:optional-dotnet-v2")
            probe = _probki_dla(zad)["odd_predicate"]
            score, _ = oceniacz(probe, "")
            beh.append(f"cs-linq:odd-predicate={round(float(score), 6)}")
            score2, _ = oceniacz(_probki_dla(zad)["odd_parenthesized"], "")
            beh.append(f"cs-linq:odd-parenthesized={round(float(score2), 6)}")
            score3, _ = oceniacz(_probki_dla(zad)["unused_odd_count"], "")
            beh.append(f"cs-linq:unused-odd-count={round(float(score3), 6)}")
        if zad.stdout_unordered:
            beh.append("stdout:unordered-multiset-v1")
        if zad.kind == "postgres" and zad.pg_require_series:
            beh.append("postgres:executed-generate-series-plan-v27-singleton-tautology")
        if zad.kind == "postgres" and (zad.sql_required_columns or zad.pg_required_types):
            beh.append(f"postgres:metadata-v1:columns={sorted(zad.sql_required_columns.items())}:types={sorted(zad.pg_required_types.items())}")
        if zad.kind in {"sql", "postgres"} and zad.sql_require_single_block:
            beh.append("sql-single-complete-fence-v1")
        if zad.kind == "sql":
            beh.append(f"sqlite:authorizer-v1:ordered={bool(zad.sql_ordered)}:forbid_windows={bool(zad.sql_forbid_windows)}")
            if zad.key == 'u-top-sql-mediana':
                beh.append('sqlite:median-extra-even-duplicates-v1')
            if zad.sql_required_columns:
                beh.append(f"sqlite:column-names-v1:{sorted(zad.sql_required_columns.items())}")
        # Mechanizm gradera to CZĘŚĆ RUBRIC (wada #85), nie tylko treść zadania.
        if zad.kind == "code" and getattr(zad, "test_code", None):
            beh.append("grader:rpc-danych-v1")
            beh.extend(_zachowanie_gradera() if grader_behaviour is None else grader_behaviour)
    else:
        # W tych zadaniach stałe próbki zachowania nie obejmują zmienionych
        # kontrprzykładów; jawnie wersjonujemy mechanizmy aktywnych evaluatorów.
        shard07_rubrics = {
            'edge-falsy-zero': 'node-nine-cases-nullish-v1',
            'linux-potok': 'bash-four-fixtures-numeric-count-sort-v3',
            'linux-xargs': 'both-replacements-and-extension-binding-v2',
            'linux-procesy': 'signal-specific-contradiction-segments-v1',
            'linux-chmod': 'explicit-extra-permission-guard-v1',
            'linux-awk-sum': 'bash-four-sums-v2',
            'linux-grep-rygory': 'bash-three-context-fixtures-v1',
            'linux-grep-c': 'bash-three-count-fixtures-v1',
            'js-closure': 'node-virtual-time-closure-v2-shared-binding-paraphrase',
            'js-array-metody': 'node-groupby-input-reduce-empty-and-exact-keys-v1',
            'js-async-await': 'distinct-conflicting-order-guard-v1',
            'js-nullish': 'bound-variables-bigint-case-sensitive-v3',
            'js-json-clone': 'structured-clone-function-guard-v2',
            'prob-u-oczekiwanie-warunkowe': 'conditional-expected-value-and-zero-mass-v3',
            'prob-v-korelacja-trzech-zmiennych': 'explicit-extrema-contradiction-guard-v1',
            'prob-v-wariancja-iloczynu': 'squared-means-guard-v3',
            'prob-h-paradoks-symulacji': 'ordinary-fluctuation-contradiction-v1',
            'prob-h-oczekiwana-liczba-prob': 'explicit-median-contradiction-v1',
            'prob-u-warunkowanie-na-zdarzeniu-ktore-nie-zaszkodzilo': 'eleventh-probability-contradiction-v1',
            'probabilistyka-h-powrot-do-poczatku': 'finite-first-return-mean-contradiction-v1',
            'olap-v-grupowanie-po-null': 'group-by-dropping-null-contradiction-v1',
            'olap-u-współczynnik-u-dynamiczny': 'filtered-same-sum-denominator-guard-v1',
            'aws-cli-s3': 'strict-cutoff-millisecond-ceiling-v4',
            'aws-cli-cloudwatch': 'shell-query-time-id-projection-guard-v4',
            'linux-systemd': 'repeatable-directives-and-restart-block-v3',
            'msbuild-target': 'direct-target-structure-and-literal-true-v4',
            'msbuild-config': 'imports-conditions-choose-structure-validation-v4',
        }
        if zad.key in shard07_rubrics:
            beh.append('shard07:' + shard07_rubrics[zad.key])
        # Wzorce próbek same nie obejmują odwróconych etykiet i kontrprzykładów
        # shardu 08. Wersję należy podnosić przy zmianie zachowania tych rubryk.
        from .tasks._internal import shard08_review as _shard08_review, shard08_semantic as _shard08_semantic
        if zad.key in _shard08_review.STRUCTURED:
            beh.append('shard08:structured-labelled-v1')
        if zad.key in {'prog-http', 'mat-macierz-jednostkowa', 'pl-gramatyka-przypadki', 'pl-homonimy',
                       'tf-state', 'dockerfile', 'rest-openapi', 'logo-podstawy',
                       'crypto-rot13', 'crypto-baza64', 'cs-review', 'cs-h-struktura-vs-klasa',
                       'py-v-domyslny-argument-mutowalny', 'prawd-h-niezalezne-nie-rozaczne',
                       'prawd-u-warunkowanie-na-sumie', 'prawd-v-bez-zwracania-i-wzor'}:
            beh.append('shards08-10:adjudicated-grading-v1')
        if zad.key == 'stat-korelacja':
            beh.append('pearson:strength-direction-limit-confounder-v2')
        if zad.key == 'prob-bayes-test':
            beh.append('bayes:bound-posterior-exact-rounded-percent-v3')
        if zad.key == 'json-h-pointer':
            beh.append('json-pointer:bound-lookup-escape-and-notation-v2')
        if zad.key == 'prog-http':
            beh.append('http:bound-example-auth-and-explicit-rate-v4')
        if zad.key == 'log-falsyfikacja':
            beh.append('logic:single-selection-and-bound-swan-colour-v3')
        if zad.key == 'wniosk-h-kwantyfikatory-i-zaprzeczenie':
            beh.append('logic:bound-existential-and-asserted-verdict-v4')
        if zad.key == 'mat-macierz-jednostkowa':
            beh.append('matrix:bound-positions-and-consistent-products-v4')
        pilot_text_rubrics = {
            'mat-hard-3-zbiornik': 'math:asserted-fill-time-in-hours-v1',
            'mat-h-pakowanie-zaokraglenie-w-gore': 'math:asserted-minimum-car-count-v1',
            'mat-prawd-rzut': 'math:asserted-dice-fraction-and-rounded-percentage-v1',
            'prawd-u-warunkowanie-na-niezajsciu': 'math:asserted-conditional-urn-result-and-dependence-v1',
            'prawd-u-dwa-etapy-bez-zalozenia': 'math:bound-defect-rate-and-conditional-second-stage-v1',
            'prob-wartosc-oczekiwana': 'math:independent-labelled-die-moments-v1',
            'logika-decyzje': 'logic:unambiguous-priority-decision-v1',
            'log-bitowe-maska': 'logic:one-agreed-decimal-per-bit-operation-v1',
            'logika-u-wiedza-o-wiedzy': 'logic:two-hat-eliminations-and-third-color-v1',
            'log-sylogizm-1': 'logic:explicit-no-and-one-sentence-countermodel-v1',
            'wniosk-u-kolejnosc-regul': 'logic:engine-selection-priority-and-stable-tiebreak-v1',
            'wniosk-u-zdanie-i-jego-negacja': 'logic:two-bound-truth-values-and-de-morgan-v1',
            'wniosk-v-regula-a-wyjatek': 'logic:inconsistency-derivation-and-operational-detection-v1',
            'wniosk-u-rozklad-nie-wynika-ze-zbioru': 'logic:finite-relations-checked-for-transitivity-v1',
            'en-u-cleft-sentences': 'english:ordered-clefts-and-independent-explanation-v1',
            'en-v-inversion': 'english:complete-inversion-sentence-rule-and-alternative-triggers-v1',
            'en-h-past-perfect-vs-past': 'english:two-past-form-slots-and-ordered-events-v1',
            'en-cloze': 'english:two-exact-numbered-cloze-options-v1',
            'pl-gramatyka-przypadki': 'polish:seven-independent-exact-case-forms-v1',
            'pl-ortografia': 'polish:positional-completions-single-comma-separated-line-v1',
            'instr-u-lancuch-przeksztalcen': 'instructions:four-independently-bound-chain-results-v1',
            'pl-h-strona-bierna-podmiot': 'polish:implicit-passive-subject-and-unknown-agent-v1',
            'json-jsonpath': 'jsonpath:adjacent-filter-and-projection-v1',
            'json-v-jcs-kanoniczny': 'json:byte-cause-and-applicable-canonicalization-rules-v1',
            'json-u-schema-rekurencja': 'json:recursive-children-base-case-depth-and-cycle-v1',
            'stat-odchylenie': 'math:bound-sigma-with-two-places-v2',
            'prob-urny-bayes': 'math:exact-bound-urn-posterior-v2',
            'mat-srednia-wazona': 'math:bound-weighted-mean-with-two-places-v2',
            'mat-wyznacznik-2x2': 'math:one-labelled-signed-determinant-v1',
            'mat-hard-1-zakup': 'math:exact-final-discount-price-in-pln-v1',
            'basic-koty-ogon': 'logic:explicit-cat-verdict-and-one-sentence-inference-v1',
            'en-grammar-tense': 'english:first-line-correction-and-labelled-finished-time-rule-v1',
            'json-u-liczba-a-lancuch': 'json:server-implementation-fault-and-coherent-id-contract-v1',
            'prob-sum-2-kostki': 'probability:one-bound-exact-or-rounded-dice-sum-eight-v1',
            'wniosk-u-regula-prawdziwa-ale-niespojna': 'logic:valid-inference-premise-verdict-and-refuted-first-premise-v1',
            'pl-czesci-mowy': 'polish:three-labelled-unhedged-parts-of-speech-v1',
            'csv-h-quote-escape': 'csv:exact-quoted-record-and-wrap-double-rule-v1',
            'mat-procent-punkty': 'math:bound-point-difference-and-relative-change-v1',
            'log-sudoku': 'logic:labelled-missing-digit-sum-v1',
            'v-top-kombinatoryka-stol': 'math:labelled-circular-seating-count-without-alternatives-v1',
            'basic-sortowanie': 'logic:every-declared-ascending-order-exact-v1',
            'en-h-false-friends': 'english:actually-meaning-correction-phenomenon-and-second-pair-v1',
            'json-v-duze-liczby': 'json:not-serialization-double-limit-and-string-remedy-v1',
            'prawd-v-kowariancja-zero-nie-znaczy-niezaleznosci': 'probability:symmetric-zero-covariance-dependence-and-linearity-v1',
            'wniosk-h-sprzecznosc-warunkow': 'logic:bound-professions-and-elimination-steps-v1',
            'pl-poprawnosc': 'polish:exact-corrected-sentence-in-presentation-markup-v1',
            'yaml-zakotwiczenia': 'yaml:anchor-alias-roles-and-inherited-host-v1',
            'stat-hard-4-rozklad-dwumianowy': 'statistics:last-declared-percent-at-least-one-six-to-tenth-v1',
            'rozum-u-trzy-etykiety': 'logic:mixed-label-box-choice-and-case-bound-contents-v1',
            'instr-v-kolejnosc-vs-tresc': 'instructions:third-letter-successor-steps-and-last-uppercase-result-v1',
            'xml-u-schema-a-typ': 'xml:bound-schema-type-mismatch-cause-and-validator-diagnosis-v1',
            'macierze-h-sluch-wierszy': 'matrices:four-degrees-of-freedom-and-two-trace-determinant-constraints-v1',
            'edge-sznurek': 'logic:last-labelled-pieces-and-cuts-without-alternatives-v1',
            'en-u-hedging-academic': 'english:hedged-on-topic-rewrite-and-two-named-devices-v1',
            'json-h-duplikaty-kluczy': 'json:typical-last-duplicate-wins-and-unspecified-by-standard-v1',
            'mat-pulapka-przelicznik': 'math:last-labelled-distance-100-metres-without-alternatives-v1',
            'rozum-logika': 'logic:last-labelled-oldest-and-youngest-without-alternatives-v1',
            'pl-rejestr': 'polish:panstwo-form-recurring-missing-invoice-and-urgent-request-v1',
            'yaml-u-wiele-dokumentow': 'yaml:load-all-documents-and-a-correct-configuration-caveat-v1',
            'en-u-cohesion-devices': 'english:two-cohesion-devices-and-named-pitfall-v1',
            'json-v-merge-patch-tablica': 'json:four-merge-patch-answers-result-null-arrays-operations-v1',
            'prob-bez-zwracania': 'probability:declared-exact-or-rounded-five-fourteenths-v1',
            'wniosk-v-z-falszu-wynika-wszystko': 'logic:implication-truth-condition-and-vacuous-content-v1',
            'pl-h-biernik-żywotność': 'polish:kota-verdict-and-animacy-bound-accusative-rule-v1',
            'yaml-h-wciecie-tabulatorem': 'yaml:tab-forbidden-editor-illusion-and-spaces-rule-v1',
            'stat-u-wielokrotne-testowanie': 'math:expected-false-positives-one-and-unjustified-claim-v1',
            'rozum-u-trzej-swiadkowie': 'reasoning:undecided-a-or-c-with-two-liars-for-b-v1',
            'instr-v-trzy-powody-bez-cyfr': 'instructions:no-digits-or-bullets-and-three-reason-kinds-v1',
            'xml-h-namespaces': 'xml:yes-shared-uri-and-prefix-alias-v1',
            'mat-mnozenie-nieprzemienne': 'math:two-bound-matrix-products-with-conflict-check-v1',
            'rozum-h-ryczalt-czy-godziny': 'reasoning:break-even-hours-and-short-job-choice-v2',
            'rozum-pulapka-wiek': 'reasoning:current-daughter-age-and-equation-v1',
            'instr-u-kazde-zdanie-inne': 'instructions:topic-and-four-independent-sentence-constraints-v1',
            'instr-u-wielopoziomowy-warunek': 'instructions:count-parity-branch-and-pitfall-v1',
            'instr-priorytet': 'polish:short-polish-result-phrases-v2',
            'instr-v-stala-dlugosc': 'polish:count-three-waste-sentences-and-separate-advice-v2',
            'log-obwod-bramki': 'logic:asserted-distributive-factoring-and-identity-v3',
            'instr-wyklucz': 'polish:api-meaning-and-format-v3',
            'yaml-h-norweski': 'yaml:two-string-encodings-and-implicit-resolution-v3',
            'yaml-u-merge-wielopoziomowy': 'yaml:two-compose-merge-links-and-explicit-key-precedence-v1',
            'yaml-v-wartosc-null': 'yaml:null-equivalence-empty-string-and-key-membership-v1',
            'xml-u-mieszany-model': 'xml:interleaved-text-mixed-type-repeatable-elements-and-order-v1',
            'xml-h-cdata-vs-escape': 'xml:cdata-escaped-characters-and-parser-effect-v1',
            'csv-v-przecinek-w-polu': 'csv:parsed-corrected-row-and-delimiter-explanation-v1',
            'csv-h-bom-utf8': 'csv:bom-file-header-mechanism-and-reading-fix-v1',
            'csv-h-newline-w-polu': 'csv:physical-lines-and-quote-aware-record-reading-v2',
            'stat-pulapka-ekstrapolacja': 'statistics:distinct-forecast-failure-causes-and-safeguard-v1',
            'u-top-urodziny-23': 'statistics:exact-birthday-percentage-field-v1',
            'mat-godzina': 'math:last-unnegated-arrival-time-1735-without-alternatives-v1',
            'logika-u-zdanie-o-sobie': 'logic:labelled-liar-values-and-count-derived-from-both-cases-v1',
            'en-v-gerund-infinitive': 'english:stop-forms-meanings-bound-to-sentences-and-verb-rule-v1',
            'yaml-h-wielolinijkowy-tekst': 'yaml:literal-and-folded-behaviour-and-use-bound-to-symbol-v1',
            'prob-karty-as': 'probability:last-plain-p-label-33-over-221-without-alternatives-v1',
            'rozum-u-paradoks-ktory-nie-jest-paradoksem': 'reasoning:asserted-assumption-sampling-type-local-and-general-fix-v1',
            'pl-u-imieslow-bierny': 'polish:predicate-and-attribute-bound-to-sentences-and-check-v1',
            'xml-v-xpath-atrybut-tekst': 'xpath:attribute-nodes-direct-text-and-both-empty-cases-v1',
            'basic-mediana-3': 'statistics:last-labelled-median-seven-without-alternatives-v1',
            'logika-tabela-prawdy': 'logic:labelled-unhedged-yes-and-valid-tautology-reason-v1',
            'instrukcje-h-liczba-od-tylu': 'instructions:exact-two-lowercase-words-reversed-any-separator-v1',
            'xml-v-xpath-os-pulapka': 'xpath:one-node-any-depth-vs-exact-path-cost-and-necessity-v1',
            'mat-obrot': 'matrices:first-vector-at-last-result-label-zero-one-v1',
            'rozum-procenty': 'reasoning:single-answer-six-without-alternatives-or-later-correction-v1',
            'en-v-modal-perfect': 'english:had-to-past-obligation-must-present-and-low-certainty-rejected-v1',
            'xml-u-streaming-bardzo-duzy': 'xml:streaming-incremental-memory-and-pitfall-as-recommendations-v1',
            'mat-h-spread-walutowy': 'math:last-pln-loss-48-78-and-percent-4-88-without-alternatives-v1',
            'zagadka-falszywa-moneta': 'logic:single-answer-two-weighings-without-alternatives-or-later-correction-v1',
            'prawd-h-niezalezne-nie-rozaczne': 'probability:intersection-one-third-product-rule-not-disjoint-and-definitions-v1',
            'rozum-pulapka-dwa-pociagi': 'reasoning:single-answer-160-km-without-alternatives-or-later-correction-v1',
            'stat-hard-3-wartosc-oczekiwana': 'statistics:signed-net-expectation-minus-1-67-loss-wording-v1',
            'zagadka-slimaki': 'logic:single-answer-eight-days-without-alternatives-or-later-correction-v1',
            'mat-dzialania': 'math:single-answer-413-without-alternatives-or-later-correction-v1',
            'logika-ukladanka': 'logic:last-celina-claim-warsaw-without-alternatives-or-negation-v1',
            'prob-bayes-maszyny': 'probability:labelled-posterior-10-over-13-correctly-rounded-single-answer-v1',
            'rozum-ciag': 'reasoning:next-term-42-with-recognised-rule-and-false-rule-zero-v1',
            'stat-h-srednia-a-mediana-dochnen': 'statistics:last-declared-mean-and-median-and-median-chosen-as-better-v1',
            'logika-rycerze': 'logic:last-non-hypothetical-type-per-person-without-alternatives-v1',
            'mac-u-wartosci-wlasne-potegi': 'matrices:values-32-243-no-need-for-a5-and-eigenvectors-kept-v1',
            'rozum-v-zdanie-prawdziwe-ale-bezuzyteczne': 'reasoning:respondents-only-and-two-described-distinct-biases-v2',
            'edge-2-plus-2': 'math:left-associative-results-at-last-field-labels-without-alternatives-v1',
            'edge-trzy-przelaczniki': 'logic:switch-plan-bound-to-heated-and-second-switch-with-decoding-v1',
            'prob-monty-hall': 'probability:switching-probability-two-thirds-single-labelled-answer-v1',
            'rozum-u-relacja-nieprzechodnia': 'reasoning:unquoted-ranking-asserted-transitivity-and-described-pitfall-v1',
            'stat-percentyl': 'statistics:last-labelled-quartiles-and-iqr-without-alternatives-or-rejected-values-v1',
            'zagadka-kompas-przeklenstwo': 'logic:last-possession-claim-three-apples-without-alternatives-v1',
            'mac-v-transpozycja-a-obrot': 'matrices:orthogonality-inverse-by-transpose-and-one-further-property-v1',
            'rozum-v-wytarta-liczba': 'reasoning:erased-number-three-and-5050-minus-5047-method-halves-v1',
            'mat-pitagoras': 'math:single-answer-side-8-at-label-without-alternatives-or-later-correction-v1',
            'edge-wiek-odwrotnie': 'logic:single-answer-sister-37-at-label-without-alternatives-or-later-correction-v1',
            'stat-rozklad-dwumianowy': 'probability:labelled-binomial-one-quarter-single-answer-v1',
            'v-top-zarowka': 'logic:last-lit-bulb-count-ten-without-alternatives-or-later-correction-v1',
            'v-top-macierz-fibonacci': 'matrices:single-answer-f101-without-alternatives-or-later-correction-v1',
            'zagadka-sprzedawca': 'logic:single-answer-cap-5-first-at-label-without-alternatives-v1',
            'mat-procent-skladany-lata': 'math:single-answer-11576-first-at-label-without-alternatives-v1',
            'log-planowanie-wiezienie': 'logic:single-answer-11-crossings-first-at-label-without-alternatives-v1',
            'prawd-u-zmienna-losowa-i-jej-funkcja': 'probability:asserted-nonuniformity-and-closed-form-density-1-over-4-sqrt-y-v1',
            'u-top-nww-1-20': 'math:single-integer-least-common-multiple-one-through-twenty-v1',
            'logika-u-kwantyfikatory': 'logic:quantifier-order-and-counterexample-without-a-shared-teacher-v1',
            'prob-zero-jedynka': 'probability:possible-continuous-singleton-and-empty-event-distinction-v1',
            'mac-v-wektory-wlasne-macierzy-osobliwej': 'matrices:singularity-and-nonzero-vectors-bound-to-eigenvalues-v1',
            'basic-mnozenie': 'math:single-exact-product-of-twelve-and-twelve-v2',
            'prawd-h-sito-paradoks': 'probability:at-least-one-detection-and-benefit-of-more-tests-v1',
            'mat-rzad': 'matrices:unambiguous-declared-rank-two-v1',
            'basic-pole-kola': 'math:exact-decimal-area-using-pi-approximation-v1',
            'prob-iloczyn-trojki': 'probability:exact-single-answer-one-eighth-for-three-heads-v1',
            'mac-u-idempotentna-i-rzut': 'matrices:nontrivial-idempotent-example-check-and-projection-v1',
            'mat-uklad-rownan': 'math:exact-values-bound-to-x-and-y-v1',
            'prawd-v-pierwsza-szostka': 'probability:mean-six-and-tail-after-three-rolls-v1',
            'mat-wartosci-wlasne': 'matrices:two-exact-eigenvalues-one-and-three-v1',
            'basic-procent': 'math:exact-result-thirty-for-fifteen-percent-of-two-hundred-v2',
            'prawd-u-warunkowanie-na-sumie': 'probability:conditional-one-fifth-and-valid-count-or-ratio-v1',
            'mat-mnozenie': 'matrices:exact-two-by-two-product-bound-to-ab-v1',
            'mat-prawd-karty': 'probability:single-exact-heart-or-face-card-probability-v1',
            'mat-sl-rzad-kolumn': 'matrices:single-exact-diagonal-sum-five-v1',
            'mat-vhard-3-szeregi': 'math:exact-geometric-series-sum-one-v2',
            'mat-macierz-odwrotna': 'matrices:exact-shape-and-entries-of-inverse-v1',
            'u-top-drogi-siatka': 'math:single-exact-grid-path-count-v1',
            'mac-u-macierz-odwrotna-nie-istnieje': 'matrices:singularity-roundoff-and-diagnostic-check-v1',
            'mat-rownanie-liniowe': 'math:exact-solution-fifteen-bound-to-x-v1',
            'mac-h-wyznacznik-sumy-nie-jest-suma': 'matrices:determinant-of-sum-and-actual-linearity-v1',
            'basic-ulamek': 'math:reduced-fraction-after-valid-calculation-or-correction-v1',
            'basic-dodawanie': 'math:one-asserted-exact-sum-forty-three-v2',
            'v-top-srednia-harmoniczna': 'math:exact-mean-speed-in-kilometres-per-hour-v1',
            'mat-hard-2-sklada-sie': 'math:exact-signed-relative-price-change-v2',
            'mat-ciag-aritmetyczny': 'math:exact-fifth-arithmetic-sequence-term-v1',
            'mat-kombinatoryka': 'math:one-exact-combination-count-v2',
            'mat-vhard-4-funkcja-kwadratowa': 'math:separate-exact-vertex-height-and-root-sum-v1',
            'u-top-cyfry-2-1000': 'math:one-exact-decimal-digit-sum-v1',
            'mat-h-kolejnosc-dzialan-potegi': 'math:independent-signed-squares-and-precedence-v1',
            'mat-geometria-trojkat': 'math:exact-area-of-thirteen-fourteen-fifteen-triangle-v1',
            'mat-logarytm': 'math:one-exact-logarithm-sum-v2',
            'mat-zbior-zbior': 'math:exact-count-outside-both-sets-v2',
            'v-top-lodz-rozum': 'math:exact-river-current-speed-in-kilometres-per-hour-v1',
            'fiz-cieplo': 'physics:exact-heat-in-kilojoules-v1',
            'fil-e-istnienie-boga': 'philosophy:ontological-argument-main-flaw-in-one-sentence-v1',
            'wiedza-h-daty-porzadek': 'history:order-dated-centuries-and-closest-pair-v1',
            'logo-v-repcount': 'logo:constant-length-cause-and-counter-inside-loop-fix-v1',
            'basic-jednostki': 'knowledge:three-numbered-si-conversions-v1',
            'fiz-energia-kinetyczna': 'physics:asserted-kinetic-energy-in-joules-v1',
            'basic-fiz-jednostka-sily': 'physics:three-bound-si-unit-names-v1',
            'fil-e-kontrapozycja': 'logic:directed-divisibility-contraposition-v1',
            'rx-h-kotwica-wielolinijkowa': 'regex:multiline-flag-and-line-start-v1',
            'basic-regex-kropka': 'regex:default-wildcard-and-literal-dot-v1',
            'rx-greedy': 'regex:greedy-lazy-matches-and-quantifier-behaviour-v1',
            'adv-h-rownanie-bez-rozwiazania': 'logic:incompatible-inequalities-empty-solution-v1',
            'anomalie-wzorzec-sekwencji': 'logic:next-prime-and-bound-composite-outlier-v1',
            'adv-h-zero-jako-ostateczna': 'math:zero-difference-of-repeating-nine-v1',
            'adv-u-dowod-1-rownasie-2': 'logic:division-step-and-zero-divisor-v2',
            'llm-uwaga': 'llm:quadratic-pairs-and-io-aware-tiles-v1',
            'rest-idempotencja': 'http:complete-verdicts-and-conditional-idempotence-v3',
            'stat-h-pvalue-to-nie-szanse': 'statistics:null-conditional-tail-and-inference-v3',
            'prob-h-moneta-pamieta-historie': 'probability:independence-half-and-gamblers-fallacy-v2',
            'en-h-countable': 'english:corrected-full-sentence-with-quantities-v4',
            'prog-async': 'programming:async-scheduling-tradeoffs-and-sentence-limit-v2',
            'pl-antonimy': 'polish:four-whole-pairs-on-separate-lines-v2',
            'en-article-choice': 'english:three-complete-articles-v2',
            'en-collocations': 'english:four-bound-prepositions-v2',
            'log-notacja-zbiorow': 'logic:four-bound-set-results-v2',
            'mat-ciag-geometryczny': 'math:single-exact-ratio-v2',
            'en-phrasal': 'english:bound-formal-verbs-v2',
            'en-idiom': 'english:separate-definition-and-work-example-v3',
            'json-h-null-vs-brak': 'json:bind-null-and-missing-effects-v2',
            'json-v-schema-warunkowy': 'json:condition-presence-and-local-closure-v3',
            'instr-h-zakaz-cyfr': 'polish:digit-free-result-and-arithmetic-pitfall-v2',
             # v4: ogloszenie wyniku rozpoznaje tez orzecznik (wynosi, rowna sie) i
             # znaczniki pogrubienia. Odcisk NIE przesunal sie sam - zadna istniejaca
             # probka zachowaniowa nie dotykala zdania typu "wynik ... wynosi 3,33",
             # wiec zmiana mechanizmu byla niewidzialna dla hashy. Numer podnoszony
             # recznie, bo to deklaracja mechanizmu, a nie pomiar bajtow pliku.
             'instr-u-format-liczbowy': 'math:bind-rounded-value-and-format-v4',
            'yaml-v-listy-wcięcia': 'yaml:parse-nested-list-example-v3',
            'wniosk-h-konieczny-czy-wystarczajacy': 'logic:two-asserted-directions-v3',
            'log-dowod-wprost': 'logic:odd-square-proof-methods-v3',
            'rest-v-201-202': 'http:async-monitor-and-progress-v2',
            'pl-v-imieslow': 'polish:bind-two-corrected-sentences-v2',
            'mat-procent-odwrotny': 'math:asserted-price-bound-to-currency-v3',
            'mat-wyznacznik-3x3': 'math:bound-determinant-and-agreeing-values-v3',
            'mat-vhard-1-mieszanie': 'math:check-added-not-final-volume-v3',
            'mat-bitowe': 'math:three-complete-conversions-required-v3',
            'pl-idiom-2': 'polish:closed-mapping-without-duplicate-positions-v2',
            'instr-3-slowa': 'polish:blue-or-azure-with-visible-word-count-v3',
            'logika-blad-wnioskowania': 'logic:bound-fallacy-verdict-and-name-v3',
            'logika-sylogizm': 'syllogism:exact-categories-and-assertion-scope-v3',
            'log-negacja-zlozona': 'logic:grouped-operands-and-inclusive-disjunction-v3',
            'en-reading': 'english:single-asserted-cache-failover-cause-v3',
            'en-language-detection': 'english:explicit-example-label-and-phrase-head-v4',
            'en-register': 'english:build-blockage-and-factual-temporal-scope-v5',
            'pl-homonimy': 'polish:whole-meanings-and-same-sense-glosses-v4',
        }
        from .tasks._internal.core_extension_238_287 import RUBRICS as core_extension_rubrics
        if details := core_extension_rubrics.get(zad.key):
            pilot_text_rubrics[zad.key] = details[1]
        from .tasks._internal.core_extension_188_237 import LABELS as core_extension_188_labels
        if label := core_extension_188_labels.get(zad.key):
            pilot_text_rubrics[zad.key] = label
        from .tasks._internal.core_extension_288_337 import RUBRICS as core_extension_288_rubrics
        if details := core_extension_288_rubrics.get(zad.key):
            pilot_text_rubrics[zad.key] = details[1]
        from .tasks._internal.core_extension_338_387 import RUBRICS as core_extension_338_rubrics
        if details := core_extension_338_rubrics.get(zad.key):
            pilot_text_rubrics[zad.key] = details[1]
        from .tasks._internal.core_extension_388_437 import RUBRICS as core_extension_388_rubrics
        if details := core_extension_388_rubrics.get(zad.key):
            pilot_text_rubrics[zad.key] = details[1]
        from .tasks._internal.core_extension_438_487 import RUBRICS as core_extension_438_rubrics
        if details := core_extension_438_rubrics.get(zad.key):
            pilot_text_rubrics[zad.key] = details[1]
        from .tasks._internal.core_extension_488_537 import RUBRICS as core_extension_488_rubrics
        if details := core_extension_488_rubrics.get(zad.key):
            pilot_text_rubrics[zad.key] = details[1]
        from .tasks._internal.core_extension_538_587 import RUBRICS as core_extension_538_rubrics
        if details := core_extension_538_rubrics.get(zad.key):
            pilot_text_rubrics[zad.key] = details[1]
        from .tasks._internal.core_extension_588_637 import RUBRICS as core_extension_588_rubrics
        if details := core_extension_588_rubrics.get(zad.key):
            pilot_text_rubrics[zad.key] = details[1]
        from .tasks._internal.core_extension_638_687 import RUBRICS as core_extension_638_rubrics
        if details := core_extension_638_rubrics.get(zad.key):
            pilot_text_rubrics[zad.key] = details[1]
        from .tasks._internal.core_extension_688_737 import RUBRICS as core_extension_688_rubrics
        if details := core_extension_688_rubrics.get(zad.key):
            pilot_text_rubrics[zad.key] = details[1]
        from .tasks._internal.core_extension_738_764 import RUBRICS as core_extension_738_rubrics
        if details := core_extension_738_rubrics.get(zad.key):
            pilot_text_rubrics[zad.key] = details[1]
        from .tasks._internal.core_extension_765_814 import RUBRICS as core_extension_765_rubrics
        if details := core_extension_765_rubrics.get(zad.key):
            pilot_text_rubrics[zad.key] = details[1]
        from .tasks._internal.core_extension_815_831 import RUBRICS as core_extension_815_rubrics
        if details := core_extension_815_rubrics.get(zad.key):
            pilot_text_rubrics[zad.key] = details[1]
        if zad.key in pilot_text_rubrics:
            beh.append(pilot_text_rubrics[zad.key])
        if zad.key in {'js-async-await', 'prog-async', 'edge-timezone', 'orm-u-wspolbieznosc-optymistyczna',
                       'ef-podstawy', 'c-v-scanf-i-niezainicjalizowana-zmienna',
                       'prawd-v-kowariancja-zero-nie-znaczy-niezaleznosci', 'stat-hard-6-przedzial',
                       'stat-h-srednia-a-mediana-dochnen', 'stat-pulapka-srednia-mediana',
                       'ts-h-wyczerpujaca-unia', 'rest-v-201-202', 'cs-nullable', 'cs-h-struktura-vs-klasa',
                       'pbi-pulapka-dax-filtr', 'powerbi-v-relacja-nieaktywna', 'wcf-bindingi'}:
            beh.append('shards07-10:adjudicated-residuals-v1')
        if zad.key in _shard08_semantic.RUBRICS:
            beh.append('shard08:limited-text-contradiction-v1')
        from .tasks._internal.shard08_contradictions import PATTERNS as shard08_contradictions
        if zad.key in shard08_contradictions:
            beh.append('shard08:explicit-false-statements-v1')
        if zad.key in {'xml-u-rekonstrukcja-dokumentu', 'xml-u-streaming-bardzo-duzy',
                       'wiedza-u-jednostki-pochodne'}:
            beh.append('shard08:alternate-answers-limited-structure-v1')
        if zad.key in {'prog-http','basic-pierwiastek-h2o','basic-jednostki',
                       'wiedza-h-przeliczniki','pl-antonimy','mat-rzad'}:
            beh.append('shard08:signed-values-and-negation-v1')
        if zad.key in {'bash-logi-bledow', 'bash-przetwarzanie', 'bash-bezpieczny-skrypt', 'cli-jq'}:
            beh.append('shard08:bash-isolated-exact-multifixture-v1')
        if zad.key == 'cli-xargs':
            beh.append('shard08:xargs-worker-randomized-two-fixtures-v1')
        if zad.key == 'cmd-zmienne':
            beh.append('shard08:cmd-static-control-order-v1')
        if zad.key == 'xml-xpath':
            beh.append('shard08:xpath-lxml-isolated-prefixed-relative-or-absolute-v2')
        if zad.key in {'bash-logi-bledow','bash-przetwarzanie','bash-bezpieczny-skrypt',
                       'cli-jq','cli-xargs','cli-grep-ripgrep','xml-xpath'}:
            beh.append('shard08:dynamic-empty-hidden-exec-fixtures-v2')
        if zad.key == 'cmd-zmienne':
            beh.append('shard08:cmd-argument-file-and-status-binding-v2')
        if zad.key == 'gh-znajdz-konfiguracje':
            beh.append('shard08:offline-gh-contents-broker-in-parent-v4')
            beh.append('shard08:gh-broker-flock-serialized-concurrency-v1')
        if zad.key == 'gh-pr-analiza':
            beh.append('shard08:gh-pr-246-bounded-search-and-file-list-v1')
        if zad.key == 'xml-u-rekonstrukcja-dokumentu':
            beh.append('shard08:xml-bounded-depth-and-size-v2')
        if zad.key == 'mat-uklad-macierzowy':
            beh.append('shard08:decimal-comma-and-conflicting-solutions-v1')
        if zad.key in {'basic-jednostki','basic-pierwiastek-h2o','wiedza-geografia',
                       'mat-macierz-jednostkowa','mat-rzad','wiedza-h-przeliczniki',
                       'wiedza-u-pierwiastek','wiedza-nauka','pl-gramatyka-przypadki',
                       'pl-czesci-mowy'}:
            beh.append('shard08:structured-field-and-number-binding-v2')
        if zad.key in {'wiedza-h-daty-porzadek','mac-u-mnozenie-macierzy-kolejnosc',
                       'wiedza-u-fizyka-szacowanie','pwsh-procesy','pwsh-pliki','pwsh-erroraction'}:
            beh.append('shard08:explicit-semantic-misbinding-guards-v2')
        if zad.key in {'wiedza-h-skala-log','xml-v-xsd-sequence-all','vb-podstawy',
                       'vb-h-option-strict','vb-u-linq-odroczone','vb-u-struktura-kopia',
                       'vb-u-watki-a-forma'}:
            beh.append('shard08:more-explicit-contradictions-v2')
        if getattr(zad.evaluator, 'checks', None):
            beh.append('git:postconditions-v2-mandatory-cmd-and-rc:' + repr(zad.evaluator.checks))
        if zad.key in {'rozum-pulapka-ilosc-krokow',
                       'rozum-u-paradoks-ktory-nie-jest-paradoksem',
                       'gcp-h-rola-podstawowa', 'gcp-v-iam-dziedziczenie', 'gcp-v-prywatne-polaczenie',
                       'gcp-v-limity-kwoty', 'gcp-h-klucz-konta-serwisowego', 'kt-h-zakres-null',
                       'hurtownia-u-konformowanie-wymiarow', 'azure-blob-upload', 'ps-blad-terminating',
                       'ps-v-cudzyslowy-rozszerzanie', 'ps-u-blad-a-terminacja',
                       'powershell-h-pipeline-a-zmienna', 'yaml-v-kotwice-merge', 'yaml-h-kotwica-zakres',
                       'yaml-u-bezpieczne-wczytywanie', 'yaml-v-tabulator',
                       'androidsdk-v-emulator-wolny', 'androidsdk-u-cicd-podpis',
                       'azure-h-replikacja-a-odczyt-po-przelaczeniu', 'wzorce-falszywy-wzorzec', 'ps-podstawy',
                       'log-paradoks-stos', 'fil-u-paradoks-postepu', 'fil-h-rozum-kant',
                       'fil-v-problem-zla', 'fil-v-wolna-wola', 'anom-u-anomalia-z-agregacji',
                       'csv-v-przecinek-w-polu', 'kod-v-strefy-czasowe-dst', 'kod-u-klucz-a-czas',
                       'dane-v-przyrostowe-ladowanie-i-duplikaty', 'dane-h-zaokraglanie-na-sumie',
                       'postgres-v-read-committed-i-niepowtarzalny-odczyt', 'postgres-h-indeks-nieuzywany'}:
            beh.append('main-and-reasoning:selected-contradiction-guards-v1')
        if zad.key == 'wniosk-u-rozklad-nie-wynika-ze-zbioru':
            beh.append('relation:explicit-arbitrary-composition-claim-v2')
        if zad.key == 'rozum-srednia':
            beh.append('mean:labeled-rejection-and-conflicting-results-v1')
        if zad.key == 'llm-kontekst-okno':
            beh.append('context:comparative-small-reduction-v6')
        if zad.key in {'ml-u-niezbalansowane-klasy', 'soap-podstawy', 'soap-pulapka-document-literal',
                       'soap-v-bezpieczenstwo-podpis', 'webforms-cykl-zycia',
                       'webforms-pulapka-isenpostback', 'webforms-h-przycisk-wielokrotny',
                       'ml-v-selekcja-cech', 'soap-u-utrzymanie-kontraktu',
                       'soap-v-wsdl-niezgodny', 'webforms-h-viewstate-wielokrotnosc'}:
            beh.append('shard06-end:limited-contradiction-guards-v1')
        # Dla formalnie tekstowych zadań wykonawczych rubryka jest deklaratywna:
        # próby zależą od izolacji, dostępności narzędzi i losowych fixture'ów.
        # Zachowujemy dotychczasowy znacznik dla już wersjonowanych zadań.
        shard08_exec={'bash-logi-bledow','bash-przetwarzanie','bash-bezpieczny-skrypt',
                      'cli-jq','cli-xargs','cli-grep-ripgrep','gh-znajdz-konfiguracje','xml-xpath'}
        if getattr(zad.evaluator, 'requires_exec', False):
            marker = 'declared-execution-no-probe-v1'
            beh.append('shard08:' + marker if zad.key in shard08_exec else marker)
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
    from .tasks._internal import core_extension_832_859 as core_extension_832
    if details := core_extension_832.RUBRICS.get(zad.key) or core_extension_832.NATIVE_CHECKS.get(zad.key):
        beh.append(details[1])
    from .tasks._internal import core_extension_860_909 as core_extension_860
    if details := core_extension_860.RUBRICS.get(zad.key) or core_extension_860.NATIVE_CHECKS.get(zad.key):
        beh.append(details[1])
    from .tasks._internal import core_extension_910_931 as core_extension_910
    if details := core_extension_910.RUBRICS.get(zad.key):
        beh.append(details[1])
    from .tasks._internal import core_extension_932_981 as core_extension_932
    if details := core_extension_932.RUBRICS.get(zad.key) or core_extension_932.NATIVE_CHECKS.get(zad.key):
        beh.append(details[1])
    from .tasks._internal import core_extension_982_1031 as core_extension_982
    if details := core_extension_982.RUBRICS.get(zad.key) or core_extension_982.NATIVE_CHECKS.get(zad.key):
        beh.append(details[1])
    from .tasks._internal import core_extension_1032_1044 as core_extension_1032
    if details := core_extension_1032.RUBRICS.get(zad.key):
        beh.append(details[1])
    from .tasks._internal import core_extension_1045_1119 as core_extension_1045
    if details := core_extension_1045.RUBRICS.get(zad.key) or core_extension_1045.NATIVE_CHECKS.get(zad.key):
        beh.append(details[1])
    from .tasks._internal import core_extension_1120_1194 as core_extension_1120
    if details := core_extension_1120.RUBRICS.get(zad.key) or core_extension_1120.NATIVE_CHECKS.get(zad.key):
        beh.append(details[1])
    from .tasks._internal import core_extension_rezerwy
    if details := core_extension_rezerwy.RUBRICS.get(zad.key):
        beh.append(details[1])
    if zad.sql_require_windows:
        beh.append('sqlite:window-function-required-v1')
    rubric = _h(tryb, *beh)
    return {"content": content, "rubric": rubric, "behaviour": " ".join(beh)}


def compute_manifest() -> dict:
    from localbench.quality import _evaluate
    from localbench.tasks import get_tasks

    zadania = {}
    grader_behaviour = None
    for zad in get_tasks():
        # Raz na manifest, nie raz na zadanie ani globalnie między przebiegami:
        # stan środowiska może się zmienić przy kolejnym wywołaniu.
        if zad.kind == 'code' and getattr(zad, 'test_code', None) and grader_behaviour is None:
            grader_behaviour = _zachowanie_gradera()
        sygn = sygnatura_zadania(zad, lambda tekst, _r="": _evaluate(zad, tekst, cs_compile=False),
                               grader_behaviour=grader_behaviour)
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
