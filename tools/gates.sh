#!/usr/bin/env bash
# ============================================================================
# Jedyna bramka localbench (#87, P2). Uruchamia WSZYSTKO SZEREGOWO.
#
# Dlaczego szeregowo: w #86 pełny pytest + validate + audit + sandbox + list
# odpalone równolegle dały `1 failed / 383 passed` i `VAL=1` (1782/1786) —
# 4 zadania `postgres` dostały `TIMEOUT po 60s`, choć PGlite było zainstalowane
# i `INFRASTRUKTURA: 0`. Po powtórzeniu bez obciążenia: 384 passed, 1786/1786,
# 297/1489/11990. To przeciążenie CPU, nie regresja. Bramka nie może sama
# produkować fałszywych alarmów, więc NIE równoleglimy ciężkich kroków.
#
# Użycie:
#   bash tools/gates.sh            # pełna bramka (CZAS BEZ POMIARU — job `full`
#                                 # w CI ma 60 min i ten limit tez nie ma pomiaru)
#   bash tools/gates.sh --quick    # platform-independent: AST + pytest
#                                 # -m "not toolchain" + sandbox + list +
#                                 # manifest + v3. Szeregowa, najwolniejsza.
#   bash tools/gates.sh --fast PLIK [PLIK...]
#                                 # pętla wewnętrzna: AST + sandbox + list +
#                                 # manifest + v3 + WYBRANE testy. NIE uruchamia
#                                 # pełnego pytesta, więc NIE jest przejściem
#                                 # bramki — służy do iteracji przed `--quick`.
#   bash tools/gates.sh --parallel=N
#                                 # to samo co --quick, ale pytest -n N
#                                 # --dist loadscope (plik trzyma sie jednego
#                                 # workera) ORAZ LOCALBENCH_WORKER_SLOTS=N.
#                                 # Te dwie liczby sa sparowane swiadomie: bez
#                                 # tego N robotow gloduje w jednej puli 64
#                                 # watkow UID i dostaje EAGAIN w srodku oceny.
#                                 # Zmierzone i dzialajace: N=4 (12:23, rc=0).
#                                 # N > 4 odrzuca start z rc=2 — to sufit rdzeni
#                                 # badanej maszyny, nie wartosc do podnoszenia
#                                 # bez pomiaru na wiekszej.
#                                 # Wymaga pytest-xdist (w extra `parallel-test`,
#                                 # wiec `pip install -e .` go NIE daje). Bez
#                                 # niego odmowa z rc=2 i podana komenda instalacji,
#                                 # zamiast czerwieni na `unrecognized arguments: -n`.
#                                 # Brak wartosci domyslnej — patrz `docs/CI.md`.
#
# Zmierzone czasy (WSL Debian, 4 rdzenie, 7,7 GB, drzewo 2026-12-10). Przy kazdej
# liczbie jest identyfikator przebiegu, bo wczesniejsze wiersze tej tabeli byly
# z roznych drzew i przez to bezwartosciowe:
#   --quick             45:22 pytesta (2722,81 s), 7650 passed, rc=0
#                       ~/gate-runs/20261210T033055Z  (drzewo po watchdogach)
#   --quick             44:57 (7640 passed, rc=0) — drzewo PRZED watchdogami,
#                       20261209T221222Z; nie porownywac z powyzszym
#   --parallel=2        35:54 (1,25x) rc=0, pula JEDEN slot, 20261209T233901Z
#   --parallel=4        27:19 (1,64x) rc=1, pula jeden slot: 1 failed = "brak
#                       wolnego slotu workera" — 20261210T024628Z
#   --parallel=4        12:23 (743,26 s = 3,67x) rc=0, 7672 passed, pula 4 sloty
#                       ~/gate-runs/20261210T043341Z-parallel4-slots  <- tryb uzywany
#   --parallel=4        11:50 (710,75 s) rc=0, 7675 passed — domkniecie bazy,
#                       ~/gate-runs/20261210T052523Z-parallel4-final (commit 7bbf87f)
#   --parallel=4        13:00 (780,91 s) rc=0, 7702 passed — POZ pkt 2 (schema 3,
#                       +27 testow); nie porownywac co do sekundy z 710,75 s
#                       ~/gate-logs/20261210T135055Z
#   --parallel=4        12:40 (760,95 s) rc=0, 7723 passed — POZ pkt 3 (para
#                       ocenione/zaplanowane, +21 testow), drzewo finalne
#                       ~/gate-logs/20261210T153134Z
#                       (poprzedni przebieg 12:20 / 740,69 s, rc=0, ten sam
#                       zestaw plikow z jedna zdublowana linia importu w
#                       mini_swe.py — ~/gate-logs/20261210T151756Z)
#   --parallel=4        18:21 (1101,99 s) rc=0, 7844 passed, 128 skipped — od
#                       `npm ci` w tools/pg PGlite dziala, wiec 121 testow
#                       przeszlo ze skipped do passed (7723/249 → 7844/128; suma
#                       pozycji bez zmian 7973). Nie porownywac tego czasu z
#                       760,95 s — to inna ilosc roboty.
#                       ~/gate-logs/20261211T022650Z
#   --parallel=4        16:48 (1008,95 s) rc=0, 7844 passed, 128 skipped, 1
#                       xfailed — powtorka, identyczne liczniki, drzewo commitu
#                       749e29e. ~/gate-logs/20261211T025233Z
#                       UWAGA o nazwach wierszy: `--parallel=N` to PODZBIOR
#                       `--quick` (parser ustawia QUICK=1, linia 112), wiec
#                       wszystkie wiersze `--parallel=` ponizej `--quick` sa
#                       rowniez `--quick --parallel=4`.
#   BEZ OPCJI (pelna)   **4276 s = 71 min 16 s calej bramki, rc=1** — pierwszy
#                       pomiar biegu szeregowego bez zadnego filtra, drzewo
#                       6031c90 przeniesione `git archive HEAD` (4640 sciezek,
#                       0 roznych blobow), PGlite z `npm ci`. Krok 1:
#                       `8024 passed, 134 skipped, 1 xfailed in 3755,75 s`
#                       (zero failures) = 87,8% calej bramki; kroki 0,2-5 zielone
#                       (`validate_tasks.py`: 1771 OK, INFRASTRUKTURA=15); krok 6
#                       czerwony Z POMIARU: zaprzeczenie 93,35% (1403/1503),
#                       keyword-dump 0,986 (999/1004), 355 czystych / 1786.
#                       ~/gate-logs/20261211T092835Z
#                       Implikacja dla CI: limit `timeout-minutes` joba `full`
#                       wynosil 60 i byl tym pomiarem przekroczony — zabity w
#                       60 min job nie dojezdza do kroku 6, czyli gubi jedyny
#                       sygnal, ktory ten job daje. Sufit idzie do 90.
#   --fast (4 pliki)    148 s (~18x)  — nie jest przejsciem bramki
#
# Naglowek tej bramki dawal dawno temu "~10-12 min" dla --quick bez pomiaru i
# `docs/CI.md` to powtarzala; konsekwencja byla konkretna — job `quick` w CI mial
# `timeout-minutes: 30` i GitHub zabijal go niezaleznie od sprawnosci kodu.
#
# Krok 1 dostaje `--durations=25`, a blok najdrozszych pozycji jest WYPISYWANY do
# logu bramki (nie gnil w kasowanym $TMP): bez wskazania najdrozszych testow
# skracanie tej liczby byloby zgadywanka.
#
# `--fast` i `--parallel` NIE lacza sie (odmowa z rc=2): przy kilku plikach start
# workera placacego ~12 s przewyzsza robote, ktora by rownoleglil.
#
# P0 (2026-11-26) — dwie zmiany w krokach 5/6:
#   * `validate_tasks.py` wypisuje `INFRA_POMINIECIA: N`. Brak narzędzia
#     (rg/kotlinc/PGlite/izolacja) jest POMINIĘCIEM, nie regresją wzorca —
#     bramka pokazuje N, ale nie czerwieni się z tego powodu.
#   * `audit_answers.py` to TERAZ TWARDA bramka semantyki, a nie „raport do
#     sprawdzenia". Dawniej `rc=1` przy niepustym `bad` było traktowane jako
#     OCZEKIWANE (czyli znane ~94% zaprzeczeń dostawało zielony build).
#     Teraz wymagamy: zaprzeczenie_pct < 5, keyword_dump_mean < 0.34 i rc=0.
#     Na obecnym rejestrze krok 6 jest CZERWONY — to zamierzone: bramka ma
#     pilnować metryki, a nie tylko tego, że audyt się uruchomił.
# ============================================================================
set -uo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT" || exit 1
export PYTHONPATH="$ROOT${PYTHONPATH:+:$PYTHONPATH}"
PY="${PYTHON:-python}"

# Bramka/CI nigdy nie akceptuje jawnego obejścia izolacji, nawet gdy sonda
# w danej chwili przechodzi (aby przypadkowy fallback nie był zielony).
UNSAFE_FLAG="$(printf '%s' "${LOCALBENCH_UNSAFE_EXEC:-}" | tr -d '[:space:]')"
case "${UNSAFE_FLAG,,}" in
    1|true|yes) echo "BŁĄD: bramka nie dopuszcza trybu UNSAFE" >&2; exit 1 ;;
esac

QUICK=0
FAST=0
PARALEL=0
TESTY=()
# Parsowanie po WSZYSTKICH argumentach, nie tylko po `$1`. Wczesniejszy szkic
# (`case "${1:-}"`) traktowal `--fast --parallel=4` jako "tryb fast z plikiem
# testu o nazwie --parallel=4": guarda o laczeniu trybow byla martwym kodem,
# a odmowa przychodzila pozniej i z innego powodu (nie ma takiego pliku).
for ARG in "${@+"$@"}"; do
    case "$ARG" in
        --quick) QUICK=1 ;;
        --parallel=*) QUICK=1; PARALEL="${ARG#--parallel=}" ;;
        --fast) FAST=1 ;;
        -h|--help)
            # Okno = caly naglowek az PRZED historia zmian (`# P0 ...`), liczone
            # dynamicznie. Sztywne `2,36p` rozjezdzalo sie przy kazdej edycji
            # komentarza i help ucil rzetelnych liczb.
            KONIEC=$(grep -n '^# P0 ' "$0" | head -1 | cut -d: -f1)
            sed -n "2,${KONIEC:-43}p" "$0"
            exit 0 ;;
        --*) echo "NIEZNANA OPCJA: $ARG (dozwolone: --quick, --parallel=N, --fast PLIK..., --help)" >&2
             exit 2 ;;
        *) if [ "$FAST" -eq 1 ]; then
               TESTY+=("$ARG")
           else
               echo "ZBEDNY ARGUMENT: $ARG — sciezki testow przyjmuje tylko --fast" >&2
               exit 2
           fi ;;
    esac
done
# `--parallel=N` to przyspieszony `--quick`, nie nowy zestaw bramek. Nie ma tu
# wartosci domyslnej: bramka domyslna pozostaje szeregowa, bo domyslenie trybu
# rownoleglego podnosi takze RLIMIT_NPROC robota (64 -> 64 x N) i to jest zmiana
# izolacji, nie tylko tempa. Cztery zielone przebiegi z rzedu sa zdane
# (12:23, 12:35, 12:12, 11:50 — 20261210T043341Z / 044836Z / 050200Z / 052523Z),
# wiec wyboru mozna uzyc swiadomie. Czlowiek juz go podjal dla CI: `quick`
# w `.github/workflows/ci.yml` wywoluje `--quick --parallel=4`, `full` zostal
# szeregowy. Ten skrypt nadal niczego nie domysla — zeby sam nie zmieniac
# izolacji kazdemu, kto odpala `bash tools/gates.sh` bez swiadomego `-n`.
# Wczesniej ten komentarz tlumaczyl odmowe #86 i falszywymi TIMEOUT-ami
# postgresa — prawdziwe dla drzewa bez skalowanej puli slotow, nie dla tego.
if [ "$PARALEL" != "0" ] && ! printf '%s' "$PARALEL" | grep -qE '^[1-9][0-9]*$'; then
    echo "BŁĄD: --parallel=N wymaga liczby calkowitej >= 1 (dostalem: '$PARALEL')." >&2
    exit 2
fi
if [ "$PARALEL" -gt 4 ]; then
    # Sufit = liczba rdzeni zmierzonej maszyny (4), NIE dowolna wartosc.
    # Historyjka jest tu cala argumentacja:
    #  * wczesniej `isolated_worker` trzymal JEDEN zamek `slot-0` na cale UID,
    #    bo RLIMIT_NPROC rozlicza sie na UID hosta. Zmierzone 2026-12-10:
    #    -n 4 = 27:19 ale rc=1 (1 failed: „brak wolnego slotu workera"), bo
    #    cztery workery stają w kolejce i przekraczaja 60 s czekania, a w tescie
    #    brak slotu jest czerwona asercja, nie pominieciem;
    #  * teraz pula jest skalowana: `LOCALBENCH_WORKER_SLOTS=N` = N zamków.
    #    Koszt jest realny i trzeba go nazywac: limit RLIMIT_NPROC kazdego
    #    robota to 64 × N, nie 64 — bez user namespace nie da sie podzielic
    #    budżetu UID na pule prywatne, więc zagwarantowane jest tylko
    #    `UID ≤ 64 × N`. Szczegóły i pilnujące tego testy: `docs/CI.md`.
    # Powyzej 4 nie ma uzasadnienia na tej maszynie. Rachunek z czystego
    # przebiegu: ideał to 2722,81/4 = 680,7 s, zmierzone 743,26 s — narzut
    # 62,6 s na cala czwórke workerów (kolekcja i import rejestru w każdym).
    # Skracanie bramki nie będzie więc równoległością, tylko mniejszą pracą.
    echo "BŁĄD: --parallel > 4 nie jest tu uzasadnione (sufit = rdzenie maszyny," >&2
    echo "      a pula slotów jest skalowana razem z nim; zob. docs/CI.md)." >&2
    exit 2
fi
if [ "$PARALEL" -gt 0 ]; then
    # Robot izolowany dostaje 64 watki × liczba slotów (RLIMIT_NPROC jest
    # naliczany na cale UID). To musi byc powiazane z -n: inaczej N workery
    # konkuruja o te sama pule 64 i pierwszy fork powyzej progu dostaje EAGAIN,
    # czyli INFRASTRUKTURA w srodku oceny. Warunkiem wpisania tej linii byl
    # pomiar: bez niej -n 4 dawalo rc=1.
    export LOCALBENCH_WORKER_SLOTS="$PARALEL"
fi
if [ "$FAST" -eq 1 ] && [ "$PARALEL" -gt 0 ]; then
    # Kazdy worker to osobny interpreter budujacy rejestr 1786 zadan od zera.
    # Przy kilku plikach koszt startu workerow przewyzsza robot, wiec `--fast`
    # celowo nie przyjmuje `-n`.
    echo "BŁĄD: --fast nie laczy sie z --parallel (koszt workera > robota)." >&2
    exit 2
fi
if [ "$FAST" -eq 1 ] && [ "${#TESTY[@]}" -eq 0 ]; then
    echo "BŁĄD: --fast wymaga listy testów, np. --fast tests/test_rdzen_lista_core_v1.py" >&2
    exit 2
fi

# Nie uruchamiaj nawet części bramki nieobsługiwanym interpreterem.
if ! "$PY" -c 'import sys; sys.exit(sys.version_info < (3, 13))' >/dev/null 2>&1; then
    if [ -z "${PYTHON:-}" ] && python3.13 -c 'import sys; sys.exit(sys.version_info < (3, 13))' >/dev/null 2>&1; then
        PY=python3.13
    else
        echo "BŁĄD: bramka wymaga Pythona 3.13 lub nowszego (ustaw PYTHON)." >&2
        exit 1
    fi
fi

# `--parallel=N` bez pytest-xdist NIE moze skonczyc sie czerwania „unrecognized
# arguments: -n". To nie regresja kodu, tylko brak zaleznosci — a w CI `pip
# install -e .` jej NIE instaluje (patrz `pyproject.toml`: xdist jest w extra
# `parallel-test`). Odmowa jest wczesna i mowi, co zainstalowac.
if [ "$PARALEL" -gt 0 ] && ! "$PY" -c 'import xdist' >/dev/null 2>&1; then
    echo "BŁĄD: --parallel=$PARALEL wymaga pytest-xdist, a interpreter $PY go nie ma." >&2
    echo "      Zainstaluj: $PY -m pip install -e '.[parallel-test]'" >&2
    exit 2
fi

TMP="$(mktemp -d)"
GATKI_CAS="$(date -u +%Y%m%dT%H%M%SZ)"
cleanup() {
    # Logi przezywaja przebieg TAKZE wtedy, gdy nic nie ustawiono, ale cos odmowilo.
    # Wczesniej przy porazce zostawalo `rm -rf $TMP`, o ile nie GATES_KEEP_LOGS=1 —
    # czyli wlasnie wowczas, gdy dowod jest potrzebny, trzeba go bylo odzyskiwac
    # ze skrawka `tail -12`. /tmp to w WSL tmpfs, wiec kopia idzie pod $HOME.
    if [ "${BLADY:-0}" -ne 0 ] || [ "${GATES_KEEP_LOGS:-0}" = "1" ]; then
        ZACHOW="${GATES_LOG_DIR:-$HOME/gate-logs}/$GATKI_CAS"
        if mkdir -p "$ZACHOW" 2>/dev/null && cp -a "$TMP/." "$ZACHOW/" 2>/dev/null; then
            printf 'Logi zachowane: %s\n' "$ZACHOW"
        else
            printf 'Logi NIE skopiowane, zostaja w %s\n' "$TMP"
            return
        fi
    fi
    rm -rf "$TMP"
}
trap cleanup EXIT

BLADY=0
ok()   { printf '  [ OK ] %s\n' "$1"; }
zle()  { printf '  [FAIL] %s\n' "$1" >&2; BLADY=$((BLADY + 1)); }
krok() { printf '\n=== %s ===\n' "$1"; }

krok "0. AST: localbench/ + tests/ + aktywne narzedzia"
"$PY" - > "$TMP/ast.out" 2>"$TMP/ast.err" <<'PY'

import ast, pathlib, sys
pliki = (list(pathlib.Path("localbench").rglob("*.py"))
         + list(pathlib.Path("tests").glob("*.py"))
         + [pathlib.Path("tools") / n for n in (
             "validate_tasks.py", "audit_answers.py", "tasks_version.py",
             "audit_max_tokens.py", "podnies_max_tokens.py", "__init__.py")])
bledy = []
for p in pliki:
    try:
        ast.parse(p.read_text(encoding="utf-8"), filename=str(p))
    except (SyntaxError, OSError) as e:
        bledy.append(f"{p}: {e}")
print(len(pliki), "plikow, bledow:", len(bledy))
for b in bledy:
    print(b)
sys.exit(1 if bledy else 0)
PY
if [ $? -eq 0 ]; then ok "$(tail -1 "$TMP/ast.out")"; else zle "AST: $(cat "$TMP/ast.out" "$TMP/ast.err")"; fi

if [ "$PARALEL" -gt 0 ]; then
    krok "1. pytest (ROWNOLEGLE -n $PARALEL, grupy zasobów przypiete do workera)"
else
    krok "1. pytest (SZEREGOWO, bez innych procesow)"
fi
if [ "$FAST" -eq 1 ]; then
    # Wybór jawnie podany przez osobę pracującą. Nie ma tu domyślnej „reprezentatywnej
    # próbki": próbka wymyślona przez narzędzie wyglądałaby jak przejście bramki, a
    # nie jest. Ścieżki są sprawdzane przed startem, bo `pytest` na nieistniejącej
    # ścieżce zwraca błąd, ale na istniejącym pliku bez testów — zero, czyli zielono.
    for t in "${TESTY[@]}"; do
        if [ ! -f "$t" ]; then zle "--fast: nie ma pliku $t"; fi
    done
    if [ "$BLADY" -ne 0 ]; then
        printf '\n=== PODSUMOWANIE: %s bledow ===\n' "$BLADY"; exit 1
    fi
    DESC="pytest (WYBRANE ${#TESTY[@]} plikow)"
    "$PY" -m pytest -q --durations=25 "${TESTY[@]}" > "$TMP/pytest.out" 2> "$TMP/pytest.err"
elif [ "$QUICK" -eq 1 ]; then
    # `--dist loadscope`, nie `load` i nie `loadgroup`:
    #  * `load` rozbija moduły między workerów, a tu część testów ma spójność
    #    wewnatrz modulu (np. test_0944 celowo rozgrzewa cache manifestu PRZED
    #    podmiana `_evaluate`) — rozbity modul to flake, nie regresja;
    #  * `loadgroup` szanowalby @pytest.mark.xdist_group, ale wtedy caly modul
    #    trafilby do workera tylko przez marker, a marker ma 5 z ~700 plikow.
    # loadscope grupuje po module: kolejnosc wewnatrz pliku zostaje, fixture o
    # zasiegu modulu nie liczy sie ponownie, rowolegnosc idzie miedzy plikami.
    XD=()
    if [ "$PARALEL" -gt 0 ]; then
        XD=(-n "$PARALEL" --dist loadscope)
        DESC="pytest -m \"not toolchain\" [-n $PARALEL --dist loadscope]"
    else
        DESC='pytest -m "not toolchain"'
    fi
    "$PY" -m pytest -m "not toolchain" -q "${XD[@]}" --durations=25 > "$TMP/pytest.out" 2> "$TMP/pytest.err"
else
    DESC='pytest tests -q'
    "$PY" -m pytest tests -q --durations=25 > "$TMP/pytest.out" 2> "$TMP/pytest.err"
fi
RC=$?
if [ "$RC" -eq 0 ]; then ok "$DESC -> $(tail -1 "$TMP/pytest.out")"
else
    # `tail -12` tu NIE wystarcza: przy porazce ostatnie linie pytesta to blok
    # `slowest N durations` + short summary, wiec dowod (traceback) byl kasowany
    # razem z $TMP. Zmierzone: przebieg -n 4 mial 1 odmowe i zero informacji
    # o niej. Wypisujemy sekcje FAILURES cala, a duracje dolaczamy osobno.
    sed -n '/= FAILURES =/,/short test summary/p' "$TMP/pytest.out" | head -120 | sed 's/^/  | /'
    tail -12 "$TMP/pytest.err" | sed 's/^/  | /'
    zle "$DESC (rc=$RC) — szczegoly powyzej; log: $(tail -1 "$TMP/pytest.out")"
fi

# Profil zostaje WYPUISANY do stdout bramki, inaczej `--durations` bezuzytecznie
# gnilo w kasowanym $TMP (zmierzone: pierwszy profil wyszedl pusty, bo krok 1
# echo wal tylko `tail -1`). Prefiks `| ` utrzymuje go w jednym strumieniu z
# logiem bramki, ktory i tak trafia do pliku przebiegu.
if grep -qE "slowest [0-9]+ durations" "$TMP/pytest.out" 2>/dev/null; then
    echo "  profil pytesta (najdrozsze pozycje):"
    grep -A 26 -E "slowest [0-9]+ durations" "$TMP/pytest.out" | tail -26 | sed 's/^/  | /'
fi

krok "2. localbench sandbox"
"$PY" -m localbench.cli sandbox > "$TMP/sb.out" 2> "$TMP/sb.err"
# (#90) Na maszynie bez zweryfikowanej izolacji `sandbox` NIE udaje sukcesu:
# raportuje "ZABLOKOWANA (fail-closed)" i sprawdza, ze wszystkie sciezki
# wykonawcze odmowily. Oba komunikaty sa poprawnym wynikiem bramki.
if [ $? -eq 0 ] && grep -q -e "wszystkie testy izolacji przeszly" \
   -e "wszystkie testy izolacji przeszły" \
   -e "ocena wykonawcza ZABLOKOWANA (fail-closed)" "$TMP/sb.out"; then
    ok "sandbox: $(tail -1 "$TMP/sb.out")"
else
    zle "sandbox: $(tail -8 "$TMP/sb.out") $(tail -8 "$TMP/sb.err")"
fi

krok "3. localbench list --tasks"
"$PY" -m localbench.cli list --tasks > "$TMP/list.out" 2> "$TMP/list.err"
RC=$?
LINIE=$(wc -l < "$TMP/list.out")
if [ "$RC" -eq 0 ] && [ "$LINIE" -gt 100 ]; then
    ok "list --tasks: EXIT=0, $LINIE linii"
else
    zle "list --tasks (rc=$RC, $LINIE linii): $(tail -6 "$TMP/list.err")"
fi

krok "4. manifest CONTENT/RUBRIC/SET zgodny z manifest/tasks-manifest.json"
"$PY" - > "$TMP/man.out" 2> "$TMP/man.err" <<'PY'
import json, os, sys
from localbench.tasks_version import compute_manifest
m = compute_manifest()
# Wersjonowany manifest jest w repo; stary results/ zachowany jako fallback
# dla lokalnych przebiegów sprzed #87.
sciezka = ("manifest/tasks-manifest.json"
           if os.path.exists("manifest/tasks-manifest.json")
           else "results/tasks-manifest.json")
z = json.load(open(sciezka, encoding="utf-8"))
zgodny = all(m[k] == z[k] for k in
             ("set_label", "content_hash", "rubric_hash", "task_count"))
print(m["set_label"], m["content_hash"][:12], m["rubric_hash"][:12],
      m["task_count"], "ZGODNY", zgodny)
sys.exit(0 if zgodny else 1)
PY
if [ $? -eq 0 ]; then ok "$(cat "$TMP/man.out")"; else zle "manifest: $(cat "$TMP/man.out" "$TMP/man.err")"; fi

krok "4b. TASK-SPEC-V3 — kontrakt bez lokalnych notatek"
"$PY" tools/v3_migracja.py --check > "$TMP/v3-man.out" 2> "$TMP/v3-man.err"
if [ $? -eq 0 ]; then ok "Manifest TaskSpec v3: $(cat "$TMP/v3-man.out")"
else zle "Manifest TaskSpec v3: $(cat "$TMP/v3-man.out" "$TMP/v3-man.err")"; fi
LOCALBENCH_NOTES= "$PY" tools/v3_audyt.py > "$TMP/v3.out" 2> "$TMP/v3.err"
if [ $? -eq 0 ]; then ok "TaskSpec v3: $(head -1 "$TMP/v3.out")"
else zle "TaskSpec v3: $(cat "$TMP/v3.out" "$TMP/v3.err")"; fi

if [ "$QUICK" -eq 0 ] && [ "$FAST" -eq 0 ]; then
    krok "5. tools/validate_tasks.py (wzorce; INFRA = pominiecie, nie regresja)"
    "$PY" tools/validate_tasks.py > "$TMP/val.out" 2> "$TMP/val.err"
    RC=$?
    INFRA=$(sed -n 's/^INFRA_POMINIECIA: \([0-9][0-9]*\).*/\1/p' "$TMP/val.out" | head -1)
    INFRA="${INFRA:-0}"
    PODSUM=$(grep -m1 '^Zadan:' "$TMP/val.out" || true)
    if [ "$RC" -eq 0 ] && grep -q "problemy: 0" "$TMP/val.out"; then
        ok "$PODSUM | INFRASTRUKTURA=$INFRA (pominięte: brak narzędzia)"
    else
        zle "validate (rc=$RC, INFRASTRUKTURA=$INFRA): $(tail -8 "$TMP/val.out") $(tail -8 "$TMP/val.err")"
    fi

    krok "6. tools/audit_answers.py — TWARDA bramka semantyki (zaprzeczenie + keyword-dump)"
    "$PY" tools/audit_answers.py > "$TMP/aud.out" 2> "$TMP/aud.err"
    RC=$?
    METRIKA=$(grep -m1 '^AUDIT_METRICS:' "$TMP/aud.out" || true)
    NEG=$(printf '%s\n' "$METRIKA" | sed -n 's/.*zaprzeczenie_pct=\([0-9.]*\).*/\1/p')
    NEG_N=$(printf '%s\n' "$METRIKA" | sed -n 's/.*zaprzeczenie_n=\([0-9][0-9]*\).*/\1/p')
    KD=$(printf '%s\n' "$METRIKA" | sed -n 's/.*keyword_dump_mean=\([0-9.]*\).*/\1/p')
    KD_N=$(printf '%s\n' "$METRIKA" | sed -n 's/.*keyword_dump_n=\([0-9][0-9]*\).*/\1/p')
    AUD_INFRA=$(printf '%s\n' "$METRIKA" | sed -n 's/.*infra=\([0-9][0-9]*\).*/\1/p')
    # Progi: < 5% zadań akceptuje zaprzeczenie; średni wynik „same frazy" < 0.34.
    # Wymagamy też niepustych próbek, żeby bramka nie przeszła „próżno".
    # awk, bo bash nie porównuje liczb zmiennoprzecinkowych. Brak metryki = awaria.
    PROGI_OK=$(awk -v n="${NEG:-999}" -v nn="${NEG_N:-0}" -v k="${KD:-999}" -v kn="${KD_N:-0}" \
                    'BEGIN { print ((nn + 0) > 0 && (kn + 0) > 0 && (n + 0) < 5 && (k + 0) < 0.34) ? 1 : 0 }')
    if [ "$RC" -eq 0 ] && [ -n "$METRIKA" ] && [ "$PROGI_OK" -eq 1 ]; then
        ok "$METRIKA | INFRASTRUKTURA=${AUD_INFRA:-0} (pominięte: brak narzędzia)"
    else
        zle "audit (rc=$RC, zaprzeczenie_pct=${NEG:-BRAK}, keyword_dump_mean=${KD:-BRAK}, INFRASTRUKTURA=${AUD_INFRA:-0}). PROGI: zaprzeczenie < 5%, keyword-dump < 0.34, rc=0. $(grep -m1 '^Zadan:' "$TMP/aud.out") $(grep -m1 '^  zaprzeczenie:' "$TMP/aud.out") $(grep -m1 '^  keyword-dump:' "$TMP/aud.out") $(tail -6 "$TMP/aud.err")"
    fi
fi

printf '\n=== PODSUMOWANIE: %s bledow ===\n' "$BLADY"
if [ "$FAST" -eq 1 ]; then
    printf 'UWAGA: tryb --fast. Pelny pytest NIE zostal uruchomiony, wiec to NIE jest\n'
    printf 'przejscie bramki. Przed push: bash tools/gates.sh --quick\n'
fi
if [ "$BLADY" -ne 0 ]; then
    printf 'Ustaw GATES_KEEP_LOGS=1, aby zachowac logi z %s\n' "$TMP" >&2
    exit 1
fi
if [ "$FAST" -eq 1 ]; then
    TRYB=fast
elif [ "$QUICK" -eq 1 ]; then
    TRYB=quick
else
    TRYB=full
fi
echo "WSZYSTKIE BRAMKI PRZESZLY ($TRYB)"
exit 0
