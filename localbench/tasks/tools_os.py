"""Powszechnie znane narzędzia (Docker, kubectl, git bisect, ssh, tar, systemd, curl, umask)
oraz system operacyjny Linux (procesy, dyski, uprawnienia, grep/awk/sed, cron, strumienie).

Zadania bash są wykonywane realnie w piaskownicy (tmpdir, bez sieci).
"""
from __future__ import annotations

from . import Task, register
from ._ext import kw, nums_all
from .shells import _bash_evaluator


def _df_du_eval(text: str, _reference: str = '') -> tuple[float, str]:
    """Wiąże opis filesystemu i ścieżek z odpowiednim poleceniem (heurystycznie)."""
    import re
    from ..util import fold_diacritics
    body = fold_diacritics((text or '').lower())
    mentions = list(re.finditer(r'(?<![\w-])(df|du)(?![\w-])', body))
    facts = {'df': False, 'du': False}
    for i, mention in enumerate(mentions):
        end = mentions[i + 1].start() if i + 1 < len(mentions) else len(body)
        segment = body[mention.end():end]
        segment = re.sub(r'[^.!?]*\?', '', segment)
        if mention.group() == 'df':
            scope = re.search(r'system(?:u|ow|y|ie)? plik|partycj|wolumin|filesystem|file system', segment)
            metric = re.search(r'zajet|woln|dostepn|pojemn|wykorzyst|uzyci', segment)
        else:
            scope = re.search(r'katalog|plik|sciez|path|file|folder', segment)
            metric = re.search(r'rozmiar|zajet|zuzyc|wykorzyst|uzyci|disk usage', segment)
        if scope and metric:
            facts[mention.group()] = True
    if all(facts.values()):
        return 1.0, 'df: system plików; du: ścieżki'
    return (0.5 if any(facts.values()) else 0.0), 'brak rozróżnienia df dla systemu plików i du dla ścieżek'

_T: list[Task] = []


def fill() -> None:
    register(_T)


# ---------------------------------------------------------------- dane do bash
NUMBERS_DATA = {"liczby.txt": "5\n42\n13\n89\n7\n"}
AWK_DATA = {"dane.csv": "a,10\nb,20\nc,30\n"}
SED_DATA = {"in.txt": "foo bar foo\nbaz foo\n"}

_T += [
    # ------------------------------------------------------------- NARZĘDZIA
    Task(key="tool-docker-podstawy", domain="narzedzia", difficulty=1, lang="pl",
         title="Narzędzia: Docker — obraz a kontener",
         prompt=("Czym różni się obraz (image) od kontenera? W poleceniu `docker run -d -p 8080:80 nginx` "
                 "wskaż, który port jest na hoście, a który w kontenerze. Format: dwa zdania."),
         max_tokens=350,
         evaluator=kw([("obraz", ["obraz", "image", "szablon", "niemutowaln", "read-only", "warstw"]),
                       ("kontener", ["kontener", "uruchomion", "instancj", "proces"]),
                       ("port", ["8080", "hosta", "host"])]),
         expect="Obraz to niemutowalny szablon (zbiór warstw), kontener to jego uruchomiona instancja. "
                "W `-p 8080:80` port 8080 jest na hoście, a 80 w kontenerze."),
    Task(key="tool-dockerfile", domain="narzedzia", difficulty=2, lang="pl",
         title="Narzędzia: Dockerfile dla aplikacji Python",
         prompt=("Napisz Dockerfile dla aplikacji Python z `requirements.txt`, uruchamianej jako "
                 "nieuprzywilejowany użytkownik. Wymagane: bazowy obraz slim (nie `latest`), instalacja "
                 "zależności, `USER`, `CMD`. Zwróć kod w ```dockerfile."),
         max_tokens=600,
         evaluator=kw([("FROM", ["from python", "from alpine", "from debian", "from ubuntu"]),
                       ("zależności", ["requirements.txt", "pip install"]),
                       ("USER", ["user "]),
                       ("CMD", ["cmd "])],
                      forbidden=["from python:latest"]),
         expect="```dockerfile\nFROM python:3.12-slim\nWORKDIR /app\nCOPY requirements.txt .\n"
                "RUN pip install --no-cache-dir -r requirements.txt\nCOPY . .\n"
                "RUN useradd -m app\nUSER app\nCMD [\"python\", \"app.py\"]\n```"),
    Task(key="tool-kubectl", domain="narzedzia", difficulty=2, lang="pl",
         title="Narzędzia: kubectl — podstawowe operacje",
         prompt=("Podaj polecenia kubectl: (1) lista podów w namespace `prod`, (2) logi poda `api-1` "
                 "z namespace `prod`, (3) wejście do shella w podzie `api-1`. "
                 "Format: trzy linie `1) ...`, `2) ...`, `3) ...`."),
         max_tokens=400,
         evaluator=kw([("get pods", ["get pods", "get po "]),
                       ("namespace", ["-n prod", "--namespace prod", "--namespace=prod", "-n=prod"]),
                       ("logs", ["logs api-1", "logs api-1"]),
                       ("exec", ["exec -it", "exec --stdin", "exec -i", "exec -t"])]),
         expect="1) kubectl get pods -n prod\n2) kubectl logs api-1 -n prod\n"
                "3) kubectl exec -it api-1 -n prod -- /bin/sh"),
    Task(key="tool-git-bisect", domain="narzedzia", difficulty=2, lang="pl",
         title="Narzędzia: git bisect",
         prompt=("Jak znaleźć commit, który wprowadził błąd, mając dobry commit `v1.0` i zły `HEAD`? "
                 "Podaj sekwencję poleceń bisect. Format: blok ```bash."),
         max_tokens=1050,
         evaluator=kw([("start", ["bisect start"]), ("bad", ["bisect bad"]), ("good", ["bisect good"]),
                       ("reset", ["bisect reset"])]),
         expect="```bash\\ngit bisect start\\ngit bisect bad\\ngit bisect good v1.0\\n"
                "# testuj kolejne commity: git bisect good / git bisect bad\\ngit bisect reset\\n```"),
    Task(key="tool-ssh-klucze", domain="narzedzia", difficulty=2, lang="pl",
         title="Narzędzia: SSH — klucze i uprawnienia",
         prompt=("Dlaczego klucz prywatny musi mieć uprawnienia 600 i co przechowuje `known_hosts`? "
                 "Format: dwa zdania."),
         max_tokens=350,
         evaluator=kw([("600", ["600", "tylko właściciel", "tylko wlasciciel", "chmod 600"]),
                       ("known_hosts", ["known_hosts", "klucz publiczny hosta", "odcisk", "fingerprint",
                                        "mitm", "man in the middle", "man-in-the-middle"])]),
         expect="600, bo SSH odmawia użycia klucza czytelnego dla innych (wyciek = przejęcie konta). "
                "`known_hosts` przechowuje klucze publiczne serwerów — chroni przed MITM."),
    Task(key="tool-tar-archiwum", domain="narzedzia", difficulty=1, lang="pl",
         title="Narzędzia: tar — archiwum i rozpakowanie (banalne)",
         prompt=("Podaj dwa polecenia: (1) spakowanie katalogu `logs` do `logs.tar.gz`, "
                 "(2) rozpakowanie `logs.tar.gz` w bieżącym katalogu. Format: blok ```bash."),
         max_tokens=300,
         evaluator=kw([("create", ["-czf", "-czvf", "czf"]), ("extract", ["-xzf", "-xzvf", "xzf"])]),
         expect="```bash\ntar -czf logs.tar.gz logs\ntar -xzf logs.tar.gz\n```"),
    Task(key="tool-systemd-unit", domain="narzedzia", difficulty=3, lang="pl",
         title="Narzędzia: systemd — unit usługi",
         prompt=("Napisz minimalny unit systemd dla usługi `/usr/local/bin/api`, uruchamianej po sieci, "
                 "z automatycznym restartem po błędzie i włączanej przy starcie systemu. "
                 "Zwróć kod w ```ini."),
         max_tokens=600,
         evaluator=kw([("sekcje", ["[unit]", "[service]", "[install]"]),
                       ("sieć", ["after=network", "after=network-online", "wants=network"]),
                       ("restart", ["restart=on-failure"]),
                       ("install", ["wantedby=multi-user.target"])]),
         expect="```ini\n[Unit]\nDescription=API\nAfter=network-online.target\nWants=network-online.target\n\n"
                "[Service]\nExecStart=/usr/local/bin/api\nRestart=on-failure\n\n"
                "[Install]\nWantedBy=multi-user.target\n```"),
    Task(key="tool-curl-json", domain="narzedzia", difficulty=2, lang="pl",
         title="Narzędzia: curl — POST z JSON",
         prompt=("Napisz polecenie `curl`, które wyśle POST z JSON-em `{\"name\": \"Ala\"}` na "
                 "`https://api.example.com/users`. Format: `curl ...`."),
         max_tokens=350,
         evaluator=kw([("POST", ["-x post", "--request post", "-xpost"]),
                       ("json", ["content-type: application/json", "content-type:application/json"]),
                       ("dane", ["-d ", "--data", "--json"])]),
         expect="curl -X POST -H 'Content-Type: application/json' -d '{\"name\": \"Ala\"}' "
                "https://api.example.com/users"),
    Task(key="tool-umask", domain="narzedzia", difficulty=3, lang="pl", tags=["edge"],
         title="Pułapka: umask a uprawnienia nowych plików",
         prompt=("Przy `umask 022` jakie uprawnienia (ósemkowo) dostanie nowy plik utworzony przez program "
                 "z domyślnym 666, a jaki nowy katalog (777)? Format: `plik: X, katalog: Y`."),
         max_tokens=350,
         evaluator=nums_all([644, 755], labels=[["plik", "katalog"]]),
         expect="plik: 644, katalog: 755 (666 & ~022 = 644; 777 & ~022 = 755)."),

    # ---------------------------------------------------------------- LINUX
    Task(key="linux-ps-zabij", domain="linux", difficulty=2, lang="pl",
         title="Linux: znajdź i zatrzymaj proces",
         prompt=("Serwer `api_server` zjada CPU. Podaj polecenia: (1) znalezienie PID po nazwie "
                 "(z pełną linią polecenia), (2) wysłanie grzecznego sygnału zakończenia. "
                 "Format: blok ```bash."),
         max_tokens=500,
         evaluator=kw([("szukanie", ["pgrep", "ps aux | grep", "ps -ef", "ps ax"]),
                       ("sygnał", ["-15", "-term", "sigterm", "kill "])]),
         expect="```bash\npgrep -af api_server\nkill -15 <PID>   # SIGTERM = grzeczna prośba o zakończenie\n```"),
    Task(key="linux-df-du", domain="linux", difficulty=1, lang="pl",
         title="Linux: df a du (banalne)",
         prompt="Czym różni się `df -h` od `du -sh *`? Który pokazuje zajętość systemu plików?",
         max_tokens=400,
         evaluator=_df_du_eval,
         expect="`df -h` pokazuje zajętość systemów plików (partycji), a `du -sh` rozmiar katalogów/plików."),
    Task(key="linux-chmod-750", domain="linux", difficulty=2, lang="pl",
         title="Linux: chmod 750",
         prompt=("Jakie uprawnienia w zapisie literowym daje `chmod 750 plik`? Format: `Uprawnienia: <rwxr-x--->`."),
         max_tokens=250,
         evaluator=lambda t, _=(""): _chmod750(t),
         expect="Uprawnienia: rwxr-x--- (właściciel rwx, grupa r-x, inni brak dostępu)."),
    Task(key="linux-grep-c", domain="linux", difficulty=2, lang="pl",
         title="Linux: liczba pasujących linii",
         prompt=("Jak policzyć w `app.log` linie zaczynające się od `ERROR`? Podaj polecenie i wyjaśnij "
                 "znaczenie `^`. Format: blok ```bash."),
         max_tokens=650,
         evaluator=kw([("grep", ["grep -c", "grep --count", "grep -c '^error'", "grep -c \"^error\""]),
                       ("kotwica", ["początek", "poczatek", "początku", "poczatku", "anchor", "kotwic"])]),
         expect="```bash\ngrep -c '^ERROR' app.log   # ^ = początek linii\n```"),
    Task(key="linux-awk-suma", domain="linux", difficulty=2, lang="pl",
         title="Linux: awk — suma kolumny",
         prompt=("Plik `dane.csv` ma dwie kolumny (nazwa, liczba). Napisz skrypt bash, który wypisze "
                 "sumę drugiej kolumny jako `SUMA: <suma>`. Zwróć kod w ```bash."),
         max_tokens=400,
         evaluator=_bash_evaluator(AWK_DATA, [("out_contains", "SUMA: 60"), ("exit_zero", "")]),
         solution="""awk -F, '{s += $2} END {print "SUMA: " s}' dane.csv"""),
    Task(key="linux-sed-zamiana", domain="linux", difficulty=2, lang="pl",
         title="Linux: sed — zamiana w pliku",
         prompt=("W pliku `in.txt` zamień każde wystąpienie `foo` na `bar` (w miejscu). "
                 "Zwróć kod w ```bash."),
         max_tokens=350,
         evaluator=_bash_evaluator(SED_DATA, [("file_contains", "in.txt::bar bar bar"),
                                              ("file_contains", "in.txt::baz bar"),
                                              ("exit_zero", "")]),
         solution="""sed -i 's/foo/bar/g' in.txt"""),
    Task(key="linux-sort-top3", domain="linux", difficulty=2, lang="pl",
         title="Linux: sort — trzy największe liczby",
         prompt=("W pliku `liczby.txt` są liczby (jedna na linię). Wypisz 3 największe w jednej linii, "
                 "oddzielone spacjami, malejąco. Zwróć kod w ```bash."),
         max_tokens=350,
         evaluator=_bash_evaluator(NUMBERS_DATA, [("out_contains", "89 42 13"), ("exit_zero", "")]),
         solution="""sort -nr liczby.txt | head -n 3 | tr '\\n' ' ' | sed 's/ $//'"""),
    Task(key="linux-glob-ryzyko", domain="linux", difficulty=2, lang="pl", tags=["edge"],
         title="Pułapka: glob i rm",
         prompt=("Dlaczego `rm *.log` bywa niebezpieczne, gdy katalog jest dokładnie określony przez "
                 "zmienną (np. `rm $DIR/*.log`)? Podaj bezpieczniejszy wariant. Format: dwa zdania + polecenie."),
         max_tokens=400,
         evaluator=kw([("pusta zmienna", ["pust", "nieustawion", "brak zmiennej", "set -u", "${dir:?",
                                          "cudzysłow", "cudzyslow", "glob"]),
                       ("bezpieczniej", ["find", "-delete", "-maxdepth", "nullglob", "test -d", "&& "])]),
         expect="Bez cudzysłowów i przy pustej zmiennej `$DIR` glob rozwinie się w katalog bieżący "
                "(albo w ścieżkę główną). Bezpieczniej: `${DIR:?brak}` w cudzysłowach albo "
                "`find \"$DIR\" -maxdepth 1 -type f -name '*.log' -delete`."),
    Task(key="linux-cron", domain="linux", difficulty=2, lang="pl",
         title="Linux: cron co 5 minut",
         prompt="Podaj wpis crona uruchamiający `/usr/local/bin/job` co 5 minut. Format: `Wpis: ...`.",
         max_tokens=250,
         evaluator=lambda t, _=(""): _cron(t),
         expect="Wpis: */5 * * * * /usr/local/bin/job"),
    Task(key="linux-stderr", domain="linux", difficulty=2, lang="pl",
         title="Linux: przekierowania strumieni",
         prompt=("Wyjaśnij, co robi `2>&1` i jakie znaczenie ma kolejność w `cmd > out.log 2>&1`. "
                 "Format: dwa zdania."),
         max_tokens=350,
         evaluator=kw([("2>&1", ["2>&1", "stderr na stdout", "błędy na standardowe wyjście",
                                 "bledy na standardowe wyjscie", "deskryptor 2"]),
                       ("kolejność", ["kolejno", "najpierw", "przed", "najpierw przekierowanie",
                                      "duplikuje", "kopiuje deskryptor"])]),
         expect="`2>&1` kieruje stderr tam, gdzie w danej chwili wskazuje stdout. Kolejność ma znaczenie: "
                "najpierw `> out.log` ustawia stdout, więc `2>&1` duplikuje go do tego samego pliku."),
    Task(key="linux-suid", domain="linux", difficulty=3, lang="pl", tags=["edge"],
         title="Pułapka: bit setuid",
         prompt=("Co robi bit setuid na pliku wykonywalnym i dlaczego bywa niebezpieczny? "
                 "Podaj jeden przykład legalnego zastosowania. Format: trzy zdania."),
         max_tokens=400,
         evaluator=kw([("setuid", ["setuid", "suid", "właściciela", "wlasciciela", "uid właściciela",
                                   "uid wlasciciela"]),
                       ("ryzyko", ["eskalacj", "uprawnie", "root", "niebezpieczn", "podatno", "wykorzyst"]),
                       ("przykład", ["passwd", "sudo", "ping", "mount", "su "])]),
         expect="Program z setuid działa z uprawnieniami właściciela pliku (często roota) — błąd w nim "
                "pozwala na eskalację uprawnień. Przykład: `passwd` (musi pisać do /etc/shadow)."),
]


# ------------------------------------------------------------------ pomocnicze
def _chmod750(text: str) -> tuple[float, str]:
    low = (text or "").lower().replace(" ", "")
    if len(low) < 4:
        return 0.0, "pusta odpowiedź"
    if "rwxr-x---" in low:
        return 1.0, "poprawnie rwxr-x---"
    permutations = ["rwxr-x--x", "rwxr-----", "rwxrwxrwx", "rw-r--r--"]
    for bad in permutations:
        if bad in low:
            return 0.0, f"błędne uprawnienia {bad}"
    return 0.0, "oczekiwano rwxr-x---"


def _cron(text: str) -> tuple[float, str]:
    import re

    body = (text or "").replace("\u00a0", " ")
    if re.search(r"\*/\s*5\s+\*\s+\*\s+\*\s+\*\s+\S+", body):
        return 1.0, "poprawnie */5 * * * *"
    if re.search(r"\*/\s*5", body):
        return 0.6, "brak pełnego wpisu (5 pól + polecenie)"
    return 0.0, "oczekiwano wpisu */5 * * * * <polecenie>"
