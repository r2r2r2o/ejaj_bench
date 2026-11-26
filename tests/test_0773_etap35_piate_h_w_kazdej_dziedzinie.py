"""test_0773_etap35_piate_h_w_kazdej_dziedzinie — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import TASKS, get_tasks
from localbench.quality import _evaluate
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


PREFIKSY_ETAP35 = (
    "wiedza-h-rok-przestepny", "rozum-h-ryczalt", "instrukcje-h-liczba-od-tylu",
    "kod-h-idempotentny", "debug-h-zero-jako-falsz", "dane-h-suma-a-srednia",
    "prog-h-lock-po-await", "csharp-h-inicjalizator", "en-h-past-perfect",
    "typescript-h-readonly-a-stale", "aws-h-koszt-nat", "terraform-h-licznik-na-mapie",
    "json-h-null-a-brak", "rest-h-kod-204", "bash-h-ifs-i-spacje", "llm-h-kontekst-rosnacy",
    "regex-h-kotwica-wielolinijkowa", "javascript-h-trojka", "msbuild-h-copy-to-output",
    "fizyka-h-moc-a-energia", "prawd-h-sito", "kryptografia-h-nonce",
    "wektory-h-rzut", "macierze-h-sluch", "narzedzia-h-ssh-agent", "logo-h-grubosc",
    "c-h-znak-ze-signed", "cpp-h-wirtualny-destruktor", "java-h-string-w-petli",
    "python-h-domyslny-argument", "yaml-h-wciecie", "powershell-h-pipeline",
    "winforms-h-invoke-a-async", "wpf-h-tryb-wiazania", "wcf-h-kontrakt-wiadomosci",
    "azure-h-kolejka-a-kolejnosc", "gcp-h-zwrotny-adres", "grpc-h-strumien-blokuje",
    "olap-h-wymiar-powolnie", "hurtownia-h-duplikat-a-klucz", "ml-h-rozklad-trening",
    "nuget-h-transitive", "soap-h-namespace", "webforms-h-viewstate-wielokrotnosc",
    "docker-h-kopiowanie-a-cache", "kubernetes-h-liveness-a-startup", "vbnet-h-on-error",
    "postgres-h-autovacuum", "orm-h-lazy-w-petli", "ef-h-zmiana-sledzenia",
    "sqlite-h-wal-a-wiele", "kotlin-h-rozszerzenie", "android-h-obrot-a-viewmodel",
    "androidsdk-h-uprawnienie", "wniosk-h-swiadomy-blad", "bledy-h-retry-bez-backoff",
    "anomalie-h-sezonowosc-podwojna", "wzorce-h-singleton-a-watki",
    "algorytmika-h-zachlanne", "probabilistyka-h-powrot-do-poczatku",
    "wiedza-h-skala-richtera", "kod-h-limit-a-strumien", "debug-h-blad-tylko-po-restarcie",
    "dane-h-filtr-na-wymiarze", "prog-h-float-w-kluczu",
    "mat-h-kolejnosc-dzialan-potegi", "pl-h-strona-bierna-podmiot",
    "xml-h-cdata-a-encje", "stat-h-srednia-a-mediana-dochnen",
    "alg-h-zlozonosc-amortyzowana", "ds-h-tablica-mieszajaca-kolizje",
    "mvvm-h-komenda-a-stan", "nhibernate-h-sesja-a-lazy",
    # ── czesc V (66 zadan) ──
    "wiedza-v-powietrze-litr", "rozum-v-wytarta-liczba", "instr-v-trzy-powody-bez-cyfr",
    "kod-v-strefy-czasowe-dst", "debug-v-cache-przy-obciazeniu", "dane-v-procenty-nie-suma",
    "prog-v-kolejnosc-blokad", "cs-v-ienumerable-odroczone", "en-v-much-many",
    "ts-v-never-wyczerpanie", "aws-v-sqs-widocznosc", "terraform-v-depends-on",
    "json-v-duze-liczby", "csv-v-bom-na-poczatku", "rest-v-429-retry-after",
    "bash-v-domyslna-a-pusta-zmienna", "llm-v-temperatura-a-powodzenie",
    "rx-v-zachlanne-a-leniwe", "linux-v-uprawnienia-suid", "js-v-null-a-undefined",
    "msbuild-v-beforetargets", "git-v-gitignore-juz-sledzone", "fiz-v-wez-ogrodowy",
    "prawd-v-pierwsza-szostka", "crypto-v-iv-wielokrotny", "vec-v-iloczyn-wektorowy-pole",
    "mac-v-transpozycja-a-obrot", "ds-v-stos-a-rekurencja", "tool-v-rsync-ukosnik",
    "logo-v-repcount", "c-v-printf-znak", "cpp-v-nrvo-a-move", "java-v-equals-hashcode",
    "py-v-domyslny-argument-mutowalny", "yaml-v-tabulator", "ps-v-obiekt-a-tekst",
    "windbg-v-symbol-path", "winforms-v-invoke-a-begininvoke", "wpf-v-inotifypropertychanged",
    "wcf-v-maxrozmiar-wiadomosci", "azure-v-queue-widocznosc", "gcp-v-iam-dziedziczenie",
    "grpc-v-deadline-przez-posrednika", "olap-v-join-a-gwiazda", "hurtownia-v-scd2-a-raport",
    "ml-v-wyciek-target-encoding", "nuget-v-central-package", "soap-v-wsdl-niezgodny",
    "webforms-v-viewstate-ukryty", "docker-v-arg-a-env", "k8s-v-probe-a-ruchu",
    "vb-v-option-strict", "pg-v-autovacuum-blokada", "orm-v-n-plus-jeden",
    "ef-v-tracking-a-projekcja", "sqlite-v-jeden-pisarz", "kt-v-kontrakty-null",
    "android-v-kontekst-wyciek", "androidsdk-v-uprawnienie-odmowa",
    "wniosk-v-regula-a-wyjatek", "bledy-v-retry-bez-idempotencji",
    "anomalie-v-zmiana-poziomu", "wzorce-v-fabryka-a-di",
    "algorytmika-v-zachlanne-nie-optymalne", "prob-v-wariancja-iloczynu",
    "powerbi-v-relacja-nieaktywna",
    # ── czesc U (74 zadania) ──
    "wiedza-u-doba-gwiazdowa", "rozum-u-trzy-etykiety", "instr-u-kazde-zdanie-inne",
    "kod-u-klucz-a-czas", "debug-u-dwa-objawy-jedna-przyczyna", "dane-u-kpi-nie-monotoniczne",
    "prog-u-lock-a-await", "cs-u-task-run-synchronizacja", "en-u-cleft-sentences",
    "ts-u-wariancja-funkcji", "aws-u-iam-rola-a-zaufanie", "terraform-u-modul-a-stan",
    "json-u-liczba-a-lancuch", "rest-u-idempotencja-put", "bash-u-while-read-podpowloka",
    "llm-u-rag-nie-wystarcza", "linux-u-swap-a-oom", "js-u-microtask-a-makrotask",
    "msbuild-u-wlasciwosc-a-item", "git-u-rebase-push-force", "fiz-u-prad-staly-a-ogniwo",
    "prawd-u-dwa-etapy-bez-zalozenia", "crypto-u-hash-a-mac", "vec-u-rozklad-na-baze",
    "mac-u-macierz-odwrotna-nie-istnieje", "ds-u-avl-a-hash", "tool-u-pipefail-kod-wyjscia",
    "logo-u-pierwiastek", "c-u-cstring-a-rozmiar", "cpp-u-shared-ptr-cycle",
    "java-u-watki-a-widocznosc", "py-u-gil-a-watki", "yaml-u-wiele-dokumentow",
    "ps-u-blad-a-terminacja", "windbg-u-heap-nie-usunieta", "winforms-u-forma-blokuje",
    "wpf-u-kolekcja-a-widok", "wcf-u-wyjatek-a-fault", "azure-u-managed-identity",
    "gcp-u-sa-impersonacja", "grpc-u-backpressure-strumien", "olap-u-liczba-a-srednia",
    "hurtownia-u-data-a-strefa", "ml-u-dryf-a-progi", "nuget-u-lock-file",
    "soap-u-ws-security", "webforms-u-sesja-a-postać", "mvvm-u-walidacja-async",
    "docker-u-warstwy-a-rozmiar", "k8s-u-requests-a-limits", "vb-u-watki-a-forma",
    "pg-u-blokada-a-transakcja", "orm-u-sekwencja-a-sesja", "ef-u-async-w-petli",
    "sqlite-u-indeks-a-kolacja", "kt-u-synchronized-a-korutyny", "android-u-obrot-a-stan",
    "androidsdk-u-watki-a-glowny", "wniosk-u-kolejnosc-regul", "bledy-u-timeout-a-states",
    "anomalie-u-sezon-a-alarm", "wzorce-u-obserwator-a-wyciek",
    "algorytmika-u-heurystyka-nie-gwarancja", "prob-u-rozklad-sumy",
    "mat-u-dowod-nie-wprost", "logika-u-kwantyfikatory", "xml-u-schema-a-typ",
    "csv-u-przyrost-wierszy", "regex-u-katastroficzne-cofanie", "stat-u-test-wielokrotny",
    "alg-u-pamiec-a-czas", "powerbi-u-context-transition", "nhibernate-u-sesja-a-watki",
)


def test_etap35_piate_h_w_kazdej_dziedzinie():
    """Etap 35: każda dziedzina ma co najmniej PIĘĆ zadań H.

    Etap 33 dał trzy, etap 34 cztery, etap 35 pięć. Przy czterech jeden trafiony
    przypadek przesuwa wynik dziedziny o 25 punktów procentowych, przy pięciu o 20 —
    czyli wynik dziedziny przestaje zależeć od jednego zadania.

    Test sprawdza próg ORAZ wszystkie bramki nowej partii: wzorzec 1,00, prompt < 0,50,
    pusta odpowiedź 0,00 i każda grupa oceny obecna w rozwiązaniu (pusta grupa to
    najczęstszy błąd przy pisaniu zadań — punkt dostaje wtedy dowolny tekst).
    """
    from collections import Counter

    from localbench.static_eval import _norm
    from localbench.tasks import DOMAINS, get_tasks

    cienkie = []
    for d in DOMAINS:
        poziomy = Counter(t.level for t in get_tasks(domains=[d]))
        ile = poziomy.get(4, 0)          # 4 = H (compute_level: d3 + edge)
        if ile < 5:
            cienkie.append(f"{d}({ile})")
    assert not cienkie, f"dziedziny z mniej niz 5 zadaniami H: {cienkie}"

    nowe = [t for t in TASKS if (t.key or "").startswith(PREFIKSY_ETAP35)]
    assert len(nowe) == len(PREFIKSY_ETAP35), (
        f"prefiksy etapu 35 trafiaja w {len(nowe)} zadan, oczekiwano {len(PREFIKSY_ETAP35)}")

    zle = []
    for t in nowe:
        if _evaluate(t, t.solution or "")[0] < 1.0:
            zle.append((t.key, "wzorzec != 1,00"))
        if _evaluate(t, t.prompt)[0] >= 0.5:
            zle.append((t.key, "prompt >= 0,50"))
        if _evaluate(t, "")[0] > 0.0:
            zle.append((t.key, "pusta odpowiedz daje punkt"))
        for grupa in getattr(t.evaluator, "requires", []):
            if not any(_norm(a) in _norm(t.solution) for a in grupa):
                zle.append((t.key, f"grupa bez trafienia: {grupa[:2]}"))
    assert not zle, f"etap 35: {len(zle)} problemow: {zle[:10]}"

