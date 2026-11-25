"""Linux shell i narzędzia systemowe: find, grep, awk, sed, uprawnienia, procesy, potoki."""
from __future__ import annotations

from ._shard07_review import pipefail
from . import Task, register
from ._ext import kw, sh_eval, sh_eval_from

_T: list[Task] = []


def fill() -> None:
    register(_T)


_T += [
    Task(key="linux-find", domain="linux", difficulty=2, lang="pl", title="Linux: find + exec",
         prompt=("Napisz polecenie `find`, które znajdzie w `/var/log` wszystkie pliki `.log` starsze niż 7 dni "
                 "i każdy usunie. Musi być bezpieczne przy pustej liście i obsługiwać nazwy ze spacjami.\n"
                 "Zwróć polecenie w ```bash."),
         max_tokens=350,
         evaluator=kw([("-name", ["-name", "-iname"]), ("-mtime", ["-mtime"]),
                       ("-delete/-exec", ["-delete", "-exec rm", "-exec rm -f"]), ("typ pliku", ["-type f"])]),
         expect="find /var/log -type f -name '*.log' -mtime +7 -delete"),
    Task(key="linux-xargs", domain="linux", difficulty=2, lang="pl", title="Linux: xargs bezpiecznie",
         prompt=("Dlaczego `find . -name '*.txt' | xargs rm` i `ls *.log | wc -l` są ryzykowne? "
                 "Podaj bezpieczne zamienniki (dwa polecenia)."),
         max_tokens=550,
         evaluator=kw([("xargs spacje/NUL", ["spacj", "null", "-0", "-null", "cudzysłow", "szczególn", "specjaln"]),
                       ("rm -rf ryzyko", ["pust", "-r", "przypadkow", "ryzyk", "bezpieczn"]),
                       ("find -exec", ["find", "-exec", "-delete", "-print0"]),
                       ("glob/wc", ["wc -c", "grep -c", "awk end", "-maxdepth"])]),
         expect="`ls | wc -l` psuje się przy pustym globie i nazwach ze znakami nowej linii — użyj `find ... -print0 | xargs -0` "
                "albo `find ... -exec rm -- {} +`; liczenie: `find . -maxdepth 1 -name '*.log' -type f -printf x | wc -c`."),
    Task(key="linux-chmod", domain="linux", difficulty=1, lang="pl", title="Linux: uprawnienia",
         prompt=("Wyjaśnij `chmod 640 plik` — kto i co może (user/group/other, odczyt/zapis/wykonanie)? "
                 "Podaj dziesiętnie i binarnie. Maksymalnie 3 zdania."),
         max_tokens=300,
         evaluator=kw([("user rw-", ["rw-", "rwx", "czyta i pisze", "odczyt i zapis", "6 (u"]),
                       ("group r", ["grupa tylko czyta", "grupa czyta", "g: r--", "tylko odczyt", "tylko czyta"]),
                       ("other ---", ["reszta nic", "inni nic", "o: ---", "brak uprawnień", "brak uprawnien"])]),
         expect="640 = 6 (u: rw-) 4 (g: r--) 0 (o: ---). Właściciel czyta i pisze, grupa tylko czyta, reszta nic. "
                "Binarnie: 110 100 000."),
    Task(key="linux-potok", domain="linux", difficulty=2, lang="pl", title="Linux: potok — 3 najczęstsze kody",
         prompt=("W pliku `access.log` (format Apache) wypisz 5 najczęstszych adresów IP w formacie `IP liczba`. "
                 "Użyj potoku: `awk` + `sort` + `uniq` + `sort -nr` + `head`.\nZwróć polecenie w ```bash."),
         max_tokens=550,
         evaluator=lambda text, _r=(""): _top_ip(text),
         expect="awk '{print $1}' access.log | sort | uniq -c | sort -nr | head -5 | awk '{print $2, $1}'"),
    Task(key="linux-awk-sum", domain="linux", difficulty=2, lang="pl", title="Linux: awk — suma kolumny",
         prompt=("Masz plik `sales.csv` z kolumnami `data;produkt;kwota`. Napisz polecenie `awk` sumujące kwoty "
                 "i wypisujące `SUMA: <liczba>` z dwoma miejscami po przecinku.\nZwróć polecenie w ```bash."),
         max_tokens=350,
         evaluator=lambda text, _r=(""): _awk_sum(text),
         expect="awk -F';' 'NR>1 {s+=$3} END {printf \"SUMA: %.2f\\n\", s}' sales.csv"),
    Task(key="linux-sed", domain="linux", difficulty=2, lang="pl", title="Linux: sed — zamiana w pliku",
         prompt=("Zamień w pliku `conf.ini` wszystkie wystąpienia `localhost` na `0.0.0.0`, zapisując zmiany "
                 "bezpośrednio w pliku, z kopią zapasową `.bak`. Podaj polecenie i wyjaśnij flagę `-i` (1 zdanie)."),
         max_tokens=350,
         evaluator=kw([("sed", ["sed"]), ("in-place", ["-i"]), ("backup", [".bak", "backup", "kopi"]),
                       ("zamiana globalna", ["/g", "globaln", "wszystkie wystąpienia", "wszystkie wystapienia"])]),
         expect="sed -i.bak 's/localhost/0.0.0.0/g' conf.ini  — flaga -i modyfikuje plik w miejscu (sufiks tworzy kopię)."),
    Task(key="linux-procesy", domain="linux", difficulty=2, lang="pl", title="Linux: procesy i sygnały",
         prompt=("Czym różni się `kill -15` od `kill -9`? Kiedy użyć którego i dlaczego `-9` bywa szkodliwe? "
                 "Maksymalnie 3 zdania."),
         max_tokens=350,
         evaluator=kw([("sigterm", ["sigterm", "sygnał 15", "sygnal 15", "grzeczn", "prosi proces", "można przechwyc"]),
                       ("sigkill", ["sigkill", "sygnał 9", "sygnal 9", "natychmiast", "nie można przechwyc", "tward"]),
                       ("szkoda -9", ["zwolnien", "zasob", "lock", "czyszczen", "niedokończon", "niedokonczon"])]),
         expect="-15 (SIGTERM) prosi proces o zakończenie — proces może posprzątać i wyjść. -9 (SIGKILL) zabija "
                "natychmiast, bez możliwości przechwycenia; szkodliwe, bo może zostawić locki, pliki tymczasowe "
                "i niedokończone transakcje."),
    Task(key="linux-dysk", domain="linux", difficulty=1, lang="pl", title="Linux: zajętość dysku",
         prompt=("Dysk jest pełny, ale `du -sh *` nie pokazuje dużych plików. Podaj 3 rzeczy do sprawdzenia "
                 "(np. usunięte-ale-otwarte pliki, inny mount) — po jednym punkcie na linię, z poleceniem."),
         max_tokens=400,
         evaluator=kw([("usunięte otwarte", ["deleted", "usunięt", "usuniet", "lsof", "otwart"]),
                       ("mount/inne systemy", ["df -h", "mount", "inny system", "tmpfs", "overlay"]),
                       ("dziennik/inode", ["inode", "df -i", "journal", "journald", "log"])]),
         expect="(1) `lsof +L1` — pliki usunięte, ale trzymane przez proces; (2) `df -h` / `findmnt` — pełny "
                "może być inny montowany system; (3) `df -i` (wyczerpane inody) i `journalctl --disk-usage`."),
    Task(key="linux-systemd", domain="linux", difficulty=3, lang="pl", title="Linux: systemd unit",
         prompt=("Napisz unit `mojaaplikacja.service` uruchamiający `/opt/app/serwer --port 8080` jako użytkownika "
                 "`app`, z restartem przy błędzie i limitem pamięci 512M.\nZwróć plik w ```ini."),
         max_tokens=900,
         evaluator=kw([("[Unit]", ["[unit]"]), ("[Service]", ["[service]"]), ("ExecStart", ["execstart"]),
                       ("User=", ["user="]), ("Restart=", ["restart="]), ("MemoryMax", ["memorymax", "memorylimit"])]),
         expect="[Unit] Description=... / [Service] ExecStart=/opt/app/serwer --port 8080, User=app, Restart=on-failure, "
                "MemoryMax=512M / [Install] WantedBy=multi-user.target"),
    Task(key="linux-grep-rygory", domain="linux", difficulty=2, lang="pl", title="Linux: grep — regexy i kontekst",
         prompt=("Napisz polecenie `grep`, które w `app.log` pokaże wszystkie linie z `ERROR` (nie `error` "
                 "wielkimi literami? uwaga: dokładnie słowo ERROR) wraz z 2 liniami kontekstu przed i po, "
                 "bez numerów linii. Podaj polecenie w ```bash."),
         max_tokens=500,
         evaluator=kw([("grep", ["grep"]), ("kontekst", ["-c 2", "-c2", "-b 2", "-a 2", "-c 2"]),
                       ("całe słowo", ["-w", "-w", "\\berror\\b", "\\bERROR\\b"])]),
         expect="grep -C 2 -w ERROR app.log"),
    Task(key="linux-ps-stdout", domain="linux", difficulty=1, lang="pl", title="Linux: stdout / stderr / exit",
         prompt=("Co robią `>`, `>>`, `2>`, `2>&1` i `$?`? Podaj po jednym zdaniu na każde, w jednej linii każdy "
                 "punkt, format `X: opis`."),
         max_tokens=350,
         evaluator=kw([(">", ["nadpis", "obcina", "zastęp", "zastep", "tworzy"]),
                       (">>", ["dopis", "dodaje", "append", "na końcu", "na koncu"]),
                       ("2>", ["błęd", "bled", "stderr"]),
                       ("2>&1", ["stderr", "stdout", "połącz", "polacz", "łączy", "laczy"]),
                       ("$?", ["kod wyjścia", "kod wyjscia", "exit", "status", "poprzedni"])]),
         expect="> nadpisuje plik; >> dopisuje na końcu; 2> przekierowuje stderr; 2>&1 kieruje stderr tam, gdzie "
                "stdout; $? to kod wyjścia ostatniego polecenia."),
    Task(key="linux-tar", domain="linux", difficulty=2, lang="pl", title="Linux: tar bezpiecznie",
         prompt=("Jak (1) spakować katalog `proj` do `proj.tar.gz`, (2) wypisać zawartość archiwum bez rozpakowania, "
                 "(3) rozpakować do katalogu `out`? Trzy polecenia w ```bash."),
         max_tokens=650,
         evaluator=kw([("create", ["-czf", "-c -z -f", "czvf", "tar -c", "tar czf"]),
                       ("list", ["-tf", "-tzf", "-t -f", "-tvf", "tar -t"]),
                       ("extract", ["-xzf", "-x -z -f", "-C out", "tar -x"])]),
         expect="tar -czf proj.tar.gz proj ; tar -tzf proj.tar.gz ; tar -xzf proj.tar.gz -C out"),
    Task(key="linux-bash-real-sum", domain="linux", difficulty=2, lang="pl", title="Bash: parsowanie CSV (realny test)",
         prompt=("Napisz skrypt bash, który z pliku `data.csv` (kolumny `id,nazwa,kwota`, separator przecinek, "
                 "pierwsza linia to nagłówek) wypisze `SUMA: <suma>` z dwoma miejscami po przecinku oraz "
                 "`MAX: <id>` dla wiersza z największą kwotą. Plik istnieje w katalogu roboczym.\n"
                 "Zwróć skrypt w ```bash."),
         max_tokens=600,
         evaluator=sh_eval_from(lambda text, _r=(""): _csv_script(text)),
         expect="awk -F',' 'NR>1 {s+=$3; if (NR==2 || $3>m) {m=$3; id=$1}} END {printf \"SUMA: %.2f\\nMAX: %s\\n\", s, id}' data.csv"),
    Task(key="linux-bash-real-rename", domain="linux", difficulty=2, lang="pl", title="Bash: masowa zmiana nazw (realny test)",
         prompt=("W katalogu są pliki `raport-2024-01.txt`, `raport-2024-02.txt`, ... Napisz skrypt, który "
                 "zmieni nazwy na `2024-01-raport.txt` (data na początek). Nie używaj `rename` (może nie być "
                 "zainstalowany).\nZwróć skrypt w ```bash."),
         max_tokens=600,
         evaluator=sh_eval_from(lambda text, _r=(""): _rename_script(text)),
         expect="for f in raport-*.txt; do mv \"$f\" \"$(echo $f | sed -E 's/raport-([0-9-]+)\\.txt/\\1-raport.txt/')\"; done"),
    Task(key="linux-bash-real-parse", domain="linux", difficulty=3, lang="pl", title="Bash: parsowanie logów do CSV (realny test)",
         prompt=("Z pliku `app.log` wypisz linie `POZIOM liczba` (np. `ERROR 3`) dla każdego poziomu, "
                 "posortowane malejąco po liczbie. Format każdej linii: `POZIOM liczba`.\n"
                 "Przykładowe linie: `2026-11-10 10:00:01 INFO start`, `2026-11-10 10:00:02 ERROR db`, "
                 "`2026-11-10 10:00:03 WARN retry`, `2026-11-10 10:00:04 ERROR timeout`.\n"
                 "Zwróć skrypt w ```bash."),
         max_tokens=600,
         evaluator=sh_eval_from(lambda text, _r=(""): _levels_script(text)),
         expect="awk '{print $3}' app.log | sort | uniq -c | sort -rn | awk '{print $2, $1}'"),
    Task(key="linux-edge-pusty-glob", domain="linux", difficulty=3, lang="pl", tags=["edge"],
         title="Edge case: pusty glob w bashu",
         prompt=("Masz skrypt `for f in *.csv; do process \"$f\"; done`. Co się stanie, gdy w katalogu nie ma "
                 "żadnego CSV? Jak to naprawić w bashu (2 sposoby, w tym `-e` i `nullglob`)?"),
         max_tokens=1000,
         evaluator=kw([("literal", ["*.csv", "dosłown", "doslown", "niezmienion", "literaln"]),
                       ("shopt/nullglob", ["nullglob", "shopt"]),
                       ("test -e/continue", ["[ -e", "-f", "test", "continue", "istnieje"])]),
         expect="Bez dopasowań bash zostawia literalne `*.csv`, więc `process \"*.csv\"` dostanie nazwę ze "
                "gwiazdką. Naprawa: `shopt -s nullglob` albo `[ -e \"$f\" ] || continue` w pętli."),
    Task(key="linux-edge-quoting", domain="linux", difficulty=3, lang="pl", tags=["edge"],
         title="Edge case: cytowanie i word splitting",
         prompt=("Dlaczego `for f in $lista` psuje nazwy ze spacjami, a `for f in \"$lista\"` też nie działa "
                 "poprawnie? Jak poprawnie iterować po nazwach plików w bashu? Podaj poprawny fragment kodu "
                 "w ```bash."),
         max_tokens=550,
         evaluator=kw([("word splitting", ["word splitting", "rozdziel", "spacj", "ifn", "ifs"]),
                       ("cudzysłow", ["cudzysłow", "cudzyslow", "quotes", "\"$f\""]),
                       ("null glob / tablica", ["nullglob", "tablic", "array", "find -print0", "mapfile", "-print0"])]),
         expect="Bez cudzysłowów bash dzieli wartość po IFS (spacje), więc nazwa ze spacją rozpada się na kawałki. "
                "Cudzysłów wokół całej zmiennej z listą daje jeden element. Poprawnie: tablica (`mapfile -d '' -t arr < <(find ... -print0)`) "
                "i `for f in \"${arr[@]}\"`, albo `find ... -print0 | while IFS= read -r -d '' f`."),
    Task(key="linux-edge-exit-code", domain="linux", difficulty=2, lang="pl", tags=["edge"],
         title="Edge case: kod wyjścia w potoku",
         prompt=("`set -o pipefail` — co zmienia i dlaczego bez niego `cmd | tee log` może zwrócić 0 mimo błędu? "
                 "Podaj status, który zwraca potok domyślnie. Maksymalnie 3 zdania."),
         max_tokens=350,
         evaluator=pipefail,
         expect="Domyślnie status potoku to status ostatniego polecenia (`tee`). "
                "Z pipefail potok zwraca status ostatniego od prawej polecenia, które zakończyło "
                "się niezerowo, a zero, gdy wszystkie się powiodły."),
]


# ---------------------------------------------------------------- evaluatory
def _top_ip(text: str) -> tuple[float, str]:
    body = (text or "").replace("`", "")
    checks = {
        "awk": "awk" in body,
        "uniq -c": "uniq -c" in body or "uniq -c" in body,
        "sort": "sort" in body,
        "sort -nr": "sort -nr" in body or "-nr" in body or "-rn" in body,
        "head -5": "head -5" in body or "head -n 5" in body,
    }
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())


def _awk_sum(text: str) -> tuple[float, str]:
    body = (text or "").replace("`", "")
    checks = {"awk": "awk" in body, "FS=;": "-F" in body and ";" in body, "suma": "+=" in body,
              "printf/format": "printf" in body or "%.2f" in body, "NR>1": "nr>1" in body.lower()}
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())


def _csv_script(text: str) -> tuple[float, str]:
    from ..util import extract_code
    from .shells import _run_bash

    script = extract_code(text or "", ("bash", "sh", "shell")) or ""
    if not script.strip():
        return 0.0, "brak skryptu bash"
    cases = [
        ("id,nazwa,kwota\n1,alfa,10.50\n2,beta,99.99\n3,gamma,5.25\n", "SUMA: 115.74\nMAX: 2\n"),
        ("id,nazwa,kwota\na,A,-9\nb,B,-2\nc,C,-4\n", "SUMA: -15.00\nMAX: b\n"),
        ("id,nazwa,kwota\nx,X,-1\ny,Y,0\nz,Z,-2\n", "SUMA: -3.00\nMAX: y\n"),
    ]
    results = [_run_bash(script, {"data.csv": data}, [("stdout_exact", expected), ("exit_zero", "EXIT=0")])
               for data, expected in cases]
    return min(score for score, _ in results), " | ".join(detail for _, detail in results)


def _rename_script(text: str) -> tuple[float, str]:
    from ..util import extract_code
    from .shells import _run_bash

    script = extract_code(text or "", ("bash", "sh", "shell")) or ""
    if not script.strip():
        return 0.0, "brak skryptu bash"
    files = {"raport-2024-01.txt": "a", "raport-2024-02.txt": "b", "inne.txt": "c"}
    score, detail = _run_bash(script, files,
                     [("file_exact", "2024-01-raport.txt::a"), ("file_exact", "2024-02-raport.txt::b"),
                      ("file_absent", "raport-2024-01.txt"), ("file_absent", "raport-2024-02.txt"),
                      ("file_exact", "inne.txt::c"), ("exit_zero", "EXIT=0")])
    # Częściowy wynik 4/6 dla samego cp przekraczał próg zaliczenia,
    # choć źródła pozostały na miejscu. Wszystkie warunki są konieczne.
    return (1.0 if score == 1.0 else 0.0), detail


def _levels_script(text: str) -> tuple[float, str]:
    from ..util import extract_code
    from .shells import _run_bash

    script = extract_code(text or "", ("bash", "sh", "shell")) or ""
    if not script.strip():
        return 0.0, "brak skryptu bash"
    log = ("2026-11-10 10:00:01 INFO start\n2026-11-10 10:00:02 ERROR db\n"
           "2026-11-10 10:00:03 WARN retry\n2026-11-10 10:00:04 ERROR timeout\n")
    # Dozwolona jest dowolna kolejność remisujących INFO i WARN.
    score_a, detail_a = _run_bash(script, {"app.log": log},
        [("stdout_exact", "ERROR 2\nINFO 1\nWARN 1\n"), ("exit_zero", "EXIT=0")])
    if score_a == 1:
        return score_a, detail_a
    score_b, detail_b = _run_bash(script, {"app.log": log},
        [("stdout_exact", "ERROR 2\nWARN 1\nINFO 1\n"), ("exit_zero", "EXIT=0")])
    return max(score_a, score_b), detail_a + " | " + detail_b
