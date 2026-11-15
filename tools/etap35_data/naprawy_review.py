# -*- coding: utf-8 -*-
"""Naprawy z code review: (1) brak importu subprocess w autobench,
(2) zbyt szeroki except w doctorze ukrywajacy ostrzezenie o DLL."""
import ast

# ── 1. autobench.py: brakujacy import subprocess ─────────────────────────────
P = "/home/user/llm-bench/localbench/autobench.py"
s = open(P, encoding="utf-8").read()
assert "import subprocess" not in s
stara = "import json\nimport os\nimport sys\nimport time\n"
nowa = "import json\nimport os\nimport subprocess\nimport sys\nimport time\n"
assert s.count(stara) == 1
s = s.replace(stara, nowa)
# przy okazji: nieuzywane importy (json, sys, ModelConfig, load_settings) — sprawdzamy czy realnie nieuzywane
for nazwa in ("json.", "sys.", "ModelConfig", "load_settings"):
    print(f"  uzyc {nazwa}: {s.count(nazwa)}")
ast.parse(s)
open(P, "w", encoding="utf-8").write(s)
print("autobench.py: dodano import subprocess")

# ── 2. cli.py: waski except zamiast Exception: pass ──────────────────────────
P = "/home/user/llm-bench/localbench/cli.py"
s = open(P, encoding="utf-8").read()

# (a) wewnetrzny blok native_ext — zostawiamy waski, ale bez cichego pass
stara_a = """            try:
                from .native_ext import toolchain_status as ext_status

                ext = ext_status()
                for name, info in ext.items():
                    st[name] = info
            except Exception:
                pass"""
nowa_a = """            try:
                from .native_ext import toolchain_status as ext_status

                ext = ext_status()
                for name, info in ext.items():
                    st[name] = info
            except ImportError:
                # modul opcjonalny (PostgreSQL/Kotlin) — brak NIE jest bledem,
                # po prostu nie pokazujemy tych dwoch pozycji
                pass"""
assert s.count(stara_a) == 1
s = s.replace(stara_a, nowa_a)

# (b) zewnetrzny blok: cala diagnostyka kompilatorow — nie moze znikac po cichu
stara_b = """        except Exception:
            pass
        print(f"Gotowe do benchmarku: {ok_count + approx_count}/{len(report)} modeli.")"""
nowa_b = """        except Exception as exc:                      # noqa: BLE001
            # Ta sekcja ma byc ODPORNA (diagnostyka nie moze wywalic `doctor`),
            # ale nie moze tez znikac po cichu: przy awarii uzytkownik zobaczylby
            # "Gotowe do benchmarku" bez informacji o brakach, a na Windows wlasnie
            # tutaj jest ostrzezenie o libstdc++-6.dll.
            print(f"!!! nie udało się sprawdzić kompilatorów: {type(exc).__name__}: {exc}")
            print("    zadania C/C++/Java mogą być w tym przebiegu pomijane")
        print(f"Gotowe do benchmarku: {ok_count + approx_count}/{len(report)} modeli.")"""
assert s.count(stara_b) == 1
s = s.replace(stara_b, nowa_b)

ast.parse(s)
open(P, "w", encoding="utf-8").write(s)
print("cli.py: waskie except + czytelny komunikat")

# ── 3. native.py: PermissionError przy listdir nie moze wywalac funkcji ──────
P = "/home/user/llm-bench/localbench/native.py"
s = open(P, encoding="utf-8").read()
stara_c = """    braki = []
    if os.path.isdir(mingw_bin):
        pliki = {f.lower() for f in os.listdir(mingw_bin)}
        for dll in ("libstdc++-6.dll", "libgcc_s_seh-1.dll", "libwinpthread-1.dll"):
            if dll.lower() not in pliki:
                braki.append(dll)
    raport["brakujace_dll"] = braki"""
nowa_c = """    braki: list[str] = []
    raport["listdir_ok"] = True
    if os.path.isdir(mingw_bin):
        try:
            pliki = {f.lower() for f in os.listdir(mingw_bin)}
        except OSError as exc:
            # Windows potrafi odmowic dostepu (WinError 5), gdy katalog jest
            # zablokowany przez antywirus albo inny proces. Nie zgadujemy wtedy
            # brakow — mowimy, ze sprawdzenia nie bylo, i to jest INFORMACJA,
            # a nie ciche "wszystko OK".
            raport["listdir_ok"] = False
            raport["listdir_blad"] = f"{type(exc).__name__}: {exc}"
            pliki = set()
        else:
            for dll in ("libstdc++-6.dll", "libgcc_s_seh-1.dll", "libwinpthread-1.dll"):
                if dll.lower() not in pliki:
                    braki.append(dll)
    raport["brakujace_dll"] = braki"""
assert s.count(stara_c) == 1
s = s.replace(stara_c, nowa_c)
ast.parse(s)
open(P, "w", encoding="utf-8").write(s)
print("native.py: PermissionError obsluzony jawnie")

# ── 4. doctor: pokaz ostrzezenie, gdy listdir sie nie udal ───────────────────
P = "/home/user/llm-bench/localbench/cli.py"
s = open(P, encoding="utf-8").read()
stara_d = """            lokal = sprawdz_narzedzia_lokalne()
            if lokal.get("mingw_dir") and not lokal.get("w_path"):"""
nowa_d = """            lokal = sprawdz_narzedzia_lokalne()
            if lokal.get("listdir_ok") is False:
                print(f"MinGW: nie udało się sprawdzić bibliotek w tools/mingw64/bin "
                      f"({lokal.get('listdir_blad')}).")
                print("       Sprawdź uprawnienia katalogu albo uruchom ponownie — bez tego "
                      "nie wiadomo, czy brakuje bibliotek DLL.")
            elif lokal.get("mingw_dir") and not lokal.get("w_path"):"""
assert s.count(stara_d) == 1
s = s.replace(stara_d, nowa_d)
ast.parse(s)
open(P, "w", encoding="utf-8").write(s)
print("cli.py: doctor pokazuje problem z listdir")
