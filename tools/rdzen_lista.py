#!/usr/bin/env python3
"""Członkostwo rdzenia `core-v1` — artefakt i walidacja kontraktu.

Realizuje pkt 1 kontraktu z `docs/walidacja-rdzenia.md` („Proponowany kontrakt
(niezaimplementowany)”): `core-v1` ma być JAWNĄ, wersjonowaną listą kluczy, gdzie
każdy wpis nosi odciski efektywnego promptu, wzorca i rubryki wraz z zależnościami
i numerem polityki oceny; lista nie może mieć duplikatów, a `experimental` jest jej
dopełnieniem raportowanym osobno.

Dlaczego to osobne narzędzie, a nie filtr w `runner`: członkostwo rdzenia jest
decyzją merytoryczną pod nadzorem, a nie wynikiem przeliczenia rejestru. Narzędzie
nie wymyśla więc odcisków — bierze je z tych samych źródeł, które liczą manifest i
wysyłają prompt, żeby lista nie mogła rozjechać się z kodem:

* odcisk efektywnego promptu → `localbench.tasks.build_user_prompt` (to, co widzi
  model, w tym dyrektywa językowa — patrz WADA #74 w `tasks_version`),
* odcisk wzorca → `localbench.v3.reference.reference_solution` (właściciel reguły
  ogrodzeń, A25),
* odciski CONTENT/RUBRIC → `localbench.tasks_version.sygnatura_zadania`,
* numer polityki oceny → `localbench.runspec.GRADER_VERSION`.

Kandydatury wywodzone są z przebiegów pilotażu (karty + rozstrzygnięcia + ślepa
recenzja), NIE z heurystyki po rejestrze. Dopuszczenie (`admitowani`) wymaga
recenzji niezależnej zgodnie z pkt 3 planu — ta lista tego nie stwierdza, więc
`admitowani` pozostaje pusty, a `status` to `kandydaci`. Walidator pilnuje, żeby
`zamrozona` nie mogła być ogłoszona przy pustej liście.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import sys
from functools import lru_cache

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))

from localbench.runspec import GRADER_VERSION            # noqa: E402
from localbench.tasks import build_user_prompt, get_tasks  # noqa: E402
from localbench.tasks_version import sygnatura_zadania   # noqa: E402
from localbench.v3.reference import reference_solution   # noqa: E402

REPO = pathlib.Path(__file__).resolve().parents[1]
SCIEZKA_LISTY = REPO / "manifest" / "core-v1.json"
PILOTE = ("pilot-rdzenia-24", "pilot-rdzenia-25", "pilot-rdzenia-25b")
AUDYTY = REPO / "JSONdata" / "audit_data"
SCHEMA = "localbench-core-membership-v1"
# Statusy rozstrzygnięcia, które NIE blokują kandydatury. `confirmed_met` = zgoda
# recenzenta z replayem; wszystko inne (m.in. `false_reject`, `mismatch`) znaczy,
# że rubryka nadal myli się na zamrożonej odpowiedzi.
DOMKNIETE = frozenset({"confirmed_met"})


def _h(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _wejdz(node, szukany: str, wypl: list) -> None:
    """Znajdz dicty z danym kluczem bez znajomości głębokości pliku."""
    if isinstance(node, dict):
        if szukany in node:
            wypl.append(node)
        for wart in node.values():
            _wejdz(wart, szukany, wypl)
    elif isinstance(node, list):
        for wart in node:
            _wejdz(wart, szukany, wypl)


def _piloci() -> dict[str, dict]:
    """Per-klucz: w jakich pilotażach brał udział i czym się skończyło."""
    st: dict[str, dict] = {}
    for partia in PILOTE:
        karty = AUDYTY / f"{partia}-karty.json"
        if not karty.exists():
            continue
        for karta in json.loads(karty.read_text(encoding="utf-8")).get("cards", []):
            klucz = karta.get("key")
            if klucz:
                st.setdefault(klucz, {"pilote": set()})["pilote"].add(partia)

        roz = []
        for plik in sorted(AUDYTY.glob(f"{partia}-rozstrzygniecia*.json")):
            _wejdz(json.loads(plik.read_text(encoding="utf-8")), "status", roz)
        for e in roz:
            klucz = e.get("key")
            if klucz:
                st.setdefault(klucz, {"pilote": set()}).setdefault("statusy", []).append(
                    (e.get("id"), e.get("status")))

        rec = []
        for plik in sorted(AUDYTY.glob(f"{partia}-slepa-recenzja*.json")):
            _wejdz(json.loads(plik.read_text(encoding="utf-8")), "full", rec)
        for e in rec:
            if e.get("key"):
                st.setdefault(e["key"], {"pilote": set()})["recenzja"] = True
    return st


def _zaleznosci(zad) -> dict:
    """Zależności odtwarzalne z DEKLARACJI zadania, nie ze środowiska.

    Środowisko (czy jest `kotlinc`) zmienia wynik, ale nie może zmieniać
    zamrożonej listy — inaczej ta sama lista dawałaby inny odcisk na każdej
    maszynie i `--check` w CI byłby loterią.
    """
    return {
        "wykonanie": bool(getattr(zad.evaluator, "requires_exec", False)),
        "rodzaj": zad.kind or "",
        "pliki_fixture": sorted((getattr(zad, "data_files", None) or {}).keys()),
    }


def zbuduj_liste(set_label: str) -> dict:
    rejestry = {zad.key: zad for zad in get_tasks()}
    pil = _piloci()
    kandydaci = []
    for klucz in sorted(pil):
        zad = rejestry.get(klucz)
        if zad is None:
            # Klucz z pilotażu wypadł z rejestru — to nie kandydatura, tylko
            # rozjazd artefaktów; zostawiamy go, żeby `--check` go pokazał.
            kandydaci.append({"klucz": klucz, "pilote": sorted(pil[klucz]["pilote"]),
                              "w_rejestrze": False, "blokada": ["klucz_nie_w_rejestrze"]})
            continue
        statusy = pil[klucz].get("statusy") or []
        blokady = sorted({f"rozstrzygniecie:{st}" for _id, st in statusy
                          if st not in DOMKNIETE})
        if not statusy:
            blokady.append("brak_rozstrzygniecia")
        if not pil[klucz].get("recenzja"):
            blokady.append("brak_slepej_recenzji")
        sygn = sygnatura_zadania(zad, zad.evaluator)
        kandydaci.append({
            "klucz": klucz,
            "w_rejestrze": True,
            "pilote": sorted(pil[klucz]["pilote"]),
            "rewizja": 1,
            "prompt_efektywny_sha256": _h(build_user_prompt(zad)),
            "wzorzec_sha256": _h(reference_solution(zad) or ""),
            "content_sha256": sygn["content"],
            "rubric_sha256": sygn["rubric"],
            "polityka_oceny": GRADER_VERSION,
            "zaleznosci": _zaleznosci(zad),
            "blokada": blokady,
        })
    return {
        "schema": SCHEMA,
        "etykieta_rdzenia": "core-v1",
        # `kandydaci` = lista istnieje i jest sprawdzalna, ale nikt nie ma
        # udokumentowanej recenzji niezależnej. `zamrozona` wymaga nie pustej
        # `admitowani` i jest pilnowana w `sprawdz`.
        "status": "kandydaci",
        "rejestr_set_label": set_label,
        "polityka_oceny": GRADER_VERSION,
        "admitowani": [],
        "kandydaci": kandydaci,
    }


def sprawdz(lista: dict) -> tuple[list[str], list[str]]:
    """(błędy, ostrzeżenia). Pusta lista błędów oznacza, że lista jest zgodna.

    Ostrzeżeniem jest tylko to, co jest oczekiwane między bumpami (inna wersja
    rejestru niż w zamrożonym wpisie) — błędem jest rozjazd, którego nie da się
    wyjaśnić decyzją: duplikat, admitowany bez wpisu, `zamrozona` przy pustej
    liście, klucz poza rejestrem albo odcisk inny niż wyliczony z rejestru.
    """
    bledy: list[str] = []
    ostrzezenia: list[str] = []
    if lista.get("schema") != SCHEMA:
        bledy.append(f"schema: oczekiwano {SCHEMA!r}")
    if lista.get("status") not in {"kandydaci", "zamrozona"}:
        bledy.append(f"status nieznany: {lista.get('status')!r}")

    admitowani = [w["klucz"] for w in lista.get("admitowani", [])]
    if lista.get("status") == "zamrozona" and not admitowani:
        bledy.append("status `zamrozona` przy pustej liście admitowanych")

    # Pkt 3 planu dopuszczenia: zapis przyjęcia wiąże identyfikację autora i
    # recenzenta, wersje, decyzję oraz dowody; recenzentem nie może być autor
    # zadania ani autor naprawy. Bez tego wpis jest deklaracją, nie przyjęciem —
    # dlatego `admitowani` nie może urosnąć „przy okazji” zielonego replaya.
    for wpis in lista.get("admitowani", []):
        powiazanie = wpis.get("przywiazanie") or {}
        braki = [pole for pole in ("autor", "recenzent", "wersja_recenzji",
                                   "decyzja", "dowody")
                 if not powiazanie.get(pole)]
        if braki:
            bledy.append(f"{wpis['klucz']}: przyjęcie bez {braki}")
        elif powiazanie["autor"] == powiazanie["recenzent"]:
            bledy.append(f"{wpis['klucz']}: autor przyjęcia jest jednocześnie recenzentem")

    klucze = [w["klucz"] for w in lista.get("kandydaci", [])]
    duplikaty = sorted({k for k in klucze if klucze.count(k) > 1})
    if duplikaty:
        bledy.append(f"duplikaty kandydatów: {duplikaty}")
    wtopione = sorted(set(admitowani) - set(klucze))
    if wtopione:
        bledy.append(f"admitowani bez wpisu kandydata: {wtopione}")

    rejestry = {zad.key: zad for zad in get_tasks()}
    biezacy_set = compute_set_label()
    for wpis in lista.get("kandydaci", []):
        klucz = wpis["klucz"]
        zad = rejestry.get(klucz)
        if zad is None:
            bledy.append(f"{klucz}: w liście, brak w rejestrze")
            continue
        if wpis.get("w_rejestrze") is False:
            bledy.append(f"{klucz}: oznaczony poza rejestrem, a istnieje")
        sygn = sygnatura_zadania(zad, zad.evaluator)
        oczekiwane = {
            "prompt_efektywny_sha256": _h(build_user_prompt(zad)),
            "wzorzec_sha256": _h(reference_solution(zad) or ""),
            "content_sha256": sygn["content"],
            "rubric_sha256": sygn["rubric"],
            "polityka_oceny": GRADER_VERSION,
        }
        for pole, wart in oczekiwane.items():
            if wpis.get(pole) not in (None, wart):
                bledy.append(f"{klucz}: {pole} niezgodny z rejestrem "
                             f"(lista {str(wpis.get(pole))[:12]}, "
                             f"rejestr {wart[:12]})")
    if lista.get("rejestr_set_label") and lista["rejestr_set_label"] != biezacy_set:
        # Inna wersja rejestru nie jest błędem samym w sobie — lista może zamrażać
        # miniony zestaw. Zgłaszamy to jednak zawsze, bo ciche trzymanie starego
        # set_label to dokładnie ten rozjazd, którego kontrakt chce uniknąć.
        ostrzezenia.append(f"rejestr_set_label {lista['rejestr_set_label']} nie jest "
                           f"bieżącym {biezacy_set}")
    return bledy, ostrzezenia


@lru_cache(maxsize=1)
def compute_set_label() -> str:
    """`lru_cache` nie jest tu optymalizacją dla wygody.

    `compute_manifest()` wywołuje oceniacze na próbkach dla wszystkich 1786 zadań.
    Bez cache każde `sprawdz()` i każdy test liczył go od nowa — zmierzone: 17
    testów walidatora zajęło 272 s, z czego niemal całość to powtarzanie tego
    samego skrótu. Rejestr jest w procesie niezymienny, więc jedno liczenie na
    proces jest poprawne i wystarczające.
    """
    from localbench.tasks_version import compute_manifest
    return compute_manifest()["set_label"]


def podsumowanie(lista: dict) -> dict:
    kandydaci = lista.get("kandydaci", [])
    powody: dict[str, int] = {}
    for wpis in kandydaci:
        for b in wpis.get("blokada", []):
            powody[b] = powody.get(b, 0) + 1
    admitowani = [w["klucz"] for w in lista.get("admitowani", [])]
    return {
        "status": lista.get("status"),
        "kandydaci": len(kandydaci),
        "admitowani": len(admitowani),
        # Pkt 1 kontraktu: `experimental` jest DOPEŁNIENIEM listy przy danej
        # wersji rejestru i raportuje się osobno — nie jest to osobny zbiór
        # utrzymywany ręcznie, tylko reszta rejestru po odjęciu rdzenia.
        "eksperymentalne": len(get_tasks()) - len(admitowani),
        "gotowi_do_recenzji": sum(1 for w in kandydaci if not w.get("blokada")),
        "powody_blokady": dict(sorted(powody.items(), key=lambda kv: (-kv[1], kv[0]))),
        "rejestr_set_label": lista.get("rejestr_set_label"),
        "polityka_oceny": lista.get("polityka_oceny"),
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Członkostwo rdzenia core-v1")
    ap.add_argument("--wpisz", action="store_true",
                    help="przelicz i zapisz manifest/core-v1.json")
    ap.add_argument("--check", action="store_true",
                    help="waliduj istniejący plik przeciw rejestrowi")
    args = ap.parse_args()

    if args.wpisz:
        lista = zbuduj_liste(compute_set_label())
        SCIEZKA_LISTY.write_text(json.dumps(lista, ensure_ascii=False, indent=2) + "\n",
                                 encoding="utf-8")
        print(json.dumps(podsumowanie(lista), ensure_ascii=False))
        return 0

    if args.check:
        if not SCIEZKA_LISTY.exists():
            print("BŁĄD: brak manifest/core-v1.json", file=sys.stderr)
            return 1
        lista = json.loads(SCIEZKA_LISTY.read_text(encoding="utf-8"))
        bledy, ostrzezenia = sprawdz(lista)
        print(json.dumps(podsumowanie(lista), ensure_ascii=False))
        for o in ostrzezenia:
            print(f"OSTRZEŻENIE: {o}")
        for b in bledy:
            print(f"BŁĄD: {b}", file=sys.stderr)
        return 1 if bledy else 0

    ap.print_help()
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
