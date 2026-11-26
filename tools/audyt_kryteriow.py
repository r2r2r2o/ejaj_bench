#!/usr/bin/env python3
"""Audyt KRYTERIÓW odpowiedzi: fałszywe pozytywy i fałszywe negatywy.

Różnica wobec `audit_answers.py`: tamten sprawdza ZADANIE (wzorzec, parafrazy,
śmieci), ten sprawdza REALNE ODPOWIEDZI z przebiegu — czy model dostał tyle
punktów, ile powinien, patrząc na treść tego, co napisał.

Wykrywane wzorce:

A. FAŁSZYWY NEGATYW — grupa nie trafiła, choć odpowiedź zawiera te same pojęcia:
   A1. odmiana: fraza wielowyrazowa, której wszystkie słowa są w odpowiedzi
       w promieniu kilkudziesięciu znaków, ale z inną końcówką
       („błędem pomiaru” vs „błędu pomiaru”) — dopasowanie dosłowne nie widzi.
   A2. kolejność: te same słowa, inna kolejność („wiersze szczegółowe”
       vs „szczegółowe wiersze”).

B. FAŁSZYWY POZYTYW — grupa trafiła, ale nie powinna:
   B1. wzorzec to liczba lub symbol (`10`, `]`, `1/52`) — trafia przypadkiem.
   B2. wzorzec krótszy niż 4 znaki i niebędący rdzeniem dłuższego słowa.
   B3. trafienie w kontekście przeczenia w tym samym zdaniu
       („nie trzeba czytać kostki” zalicza grupę „czyta kostki”).

C. TANIE PUNKTY — pełny punkt za odpowiedź bardzo krótką na trudnym zadaniu
   albo bez ani jednego słowa.

Wejście: JSON przebiegu z `models[].quality.tasks[]`
(pola: `key`, `score`, `answer`) — np. świeże `results/latest.json` po
`python -m localbench run ...`.

Kluczowa decyzja: wzorzec JEDNOWYRAZOWY nie jest stemowany. „errorprovider”
to nazwa własna — jeśli jej nie ma, grupa słusznie nie trafia, a stemowanie
zrobiłoby z niej „erro” i zgłosiło fałszywy alarm (sprawdzone na
`winforms-h-errorprovider`). Stemowanie ma sens tylko dla fraz, gdzie odmienia
się poszczególne słowa.

Użycie:
    python3 tools/audyt_kryteriow.py --run results/latest.json
    python3 tools/audyt_kryteriow.py --run A.json --run B.json --json out.json
    python3 tools/audyt_kryteriow.py --run A.json --pokaz 40
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass, field

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from localbench.static_eval import _norm, trafienie  # noqa: E402
from localbench.tasks import get_tasks  # noqa: E402

# Słowa zbyt ogólne, żeby samodzielnie dowodzić odpowiedzi na pytanie.
GENERYCZNE = {
    "dane", "kod", "plik", "pliki", "linia", "linie", "wiersz", "wiersze",
    "tabela", "tabeli", "funkcja", "funkcje", "zmienna", "zmienne", "wartosci",
    "wartosc", "wynik", "wyniki", "test", "testy", "klasa", "klasy", "obiekt",
    "metoda", "metody", "zmiana", "liczba", "liczby", "lista", "listy",
    "krok", "kroki", "opcja", "opcje", "parametr", "dane.", "uzycie",
}

PRZECZENIA = ("nie ", "bez ", "nigdy ", "brak ", "zamiast ", "unikaj",
              "odradzam", "nie nalezy", "nie trzeba", "nie wolno", "niewskazane",
              "nie jest", "nie ma")

# Znaki kończące zdanie — przeczenie liczy się tylko w obrębie jednego zdania.
KONIEC_ZDANIA = re.compile(r"[.;:!?]\s")

ROZMIAR_OKNA = 140      # promień, w którym szukamy słów frazy
MIN_DL_SLOWA = 4        # krótsze słowa („do”, „na”, „i”) pomijamy w dopasowaniu po rdzeniu


def _slowa(tekst: str) -> list[str]:
    return re.findall(r"[a-z0-9_]+", tekst)


def _rdzen(s: str) -> str:
    """Rdzeń do dopasowania odmiany: pierwsze 4 znaki (błędem/błędu → 'bled')."""
    return s[:4] if len(s) > 4 else s


def _fraza_po_rdzeniach(fraza: str, body: str) -> bool:
    """Czy słowa frazy tworzą w odpowiedzi ZWARTY ciąg (odmiana, inna kolejność).

    Wymagamy sąsiedztwa, nie „gdzieś w oknie 140 znaków”. Bez tego dostawaliśmy
    fałszywe alarmy: grupa „duże obiekty” trafiała w zdaniu „…tworzenia dużej
    liczby małych obiektów…” (przeciwieństwo tezy), a grupa „tekst z
    pod-elementów” w „…sumę wszystkich tekstowych dzieci…”. Oba to NIE
    fałszywe negatywy — kryterium zadziałało poprawnie.

    Dopuszczamy do 2 słów wtrąconych między kolejnymi słowami frazy
    („błędem **pomiaru**” → „błędu **tego** pomiaru”) i kolejność odwróconą.
    """
    slowa = [w for w in _slowa(fraza) if len(w) >= MIN_DL_SLOWA]
    if len(slowa) < 2:
        return False
    luzy = r"(?:\W+\w+){0,2}\W+"
    wzor = luzy.join(re.escape(_rdzen(w)) for w in slowa)
    if re.search(wzor, body):
        return True
    wzor_odwrotny = luzy.join(re.escape(_rdzen(w)) for w in reversed(slowa))
    return re.search(wzor_odwrotny, body) is not None


def _synonim_z_promptu(alts: list[str], prompt: str) -> str | None:
    """Synonim, który jest dosłownie w treści pytania — punkt za przepisanie.

    Zmierzone na `prog-u-hash-i-degeneracja`: grupa `lawinow` przyjmowała
    synonim „reszta z dzielenia”, który stoi w samym pytaniu („…zwraca resztę
    z dzielenia przez 1000”). Model, który przepisał założenie zadania, zbierał
    punkt nie odpowiadając na pytanie. Sprawdzamy tylko synonimy ≥2 słów —
    pojedynczy termin („pęd”, „zakres”) jest w pytaniu z konieczności.
    """
    for a in alts:
        slowa = [w for w in _slowa(_norm(a)) if len(w) >= MIN_DL_SLOWA]
        if len(slowa) >= 2 and _norm(a) in prompt:
            return a
    return None


KONCOWKI = tuple(dict.fromkeys(("ow", "ami", "ach", "em", "ie", "om", "ego", "ych", "ej",
            "u", "y", "i", "a", "e", "o", "ą", "ę", "s", "es", "le", "li", "ly",
            "owej", "owych", "owym", "nego", "nymi", "ość", "ości", "iem",
            "cie", "nia", "nie", "ciu")))
PRZEDROSTKI_PRZECZACE = ("nie", "bez", "brak")
# Końcówki tworzące derywat od tego samego rdzenia (nie zmieniają znaczenia).
DERYWATY = ("ward", "wards", "ing", "ings", "enie", "enia", "eniu", "eniem",
            "anie", "ania", "aniu", "aniem", "cie", "cia", "ciu", "ciem",
            "acja", "acji", "acje", "ację", "owy", "owe", "owa", "owych", "owym")


def _kolizja_z_przedrostkiem(wzorzec: str, body: str) -> str | None:
    """Wzorzec trafia w słowo z przedrostkiem przeczącym — znaczenie odwrotne.

    Zmierzone: grupa `czekan` (czekanie) zaliczona przez „nie**oczekiwan**e
    struktury danych” (unexpected), grupa `pośredni` przez „bez**pośredni**o”.
    Odpowiedź mówi coś przeciwnego niż kryterium i dostaje punkt.
    """
    for m in re.finditer(re.escape(wzorzec), body):
        start = m.start()
        # początek słowa gospodarza
        a = start
        while a > 0 and body[a - 1].isalnum():
            a -= 1
        prefiks = body[a:start]
        if prefiks in PRZEDROSTKI_PRZECZACE:
            b = m.end()
            while b < len(body) and body[b].isalnum():
                b += 1
            return body[a:b]
    return None


def _obce_znaczenie(wzorzec: str, body: str) -> str | None:
    """Krótki wzorzec trafia w dłuższy wyraz, którego końcówka nie jest odmianą.

    `log` w „logika” (nie: logi/logów), `ini` w „inicjalizacja”. Odmiana
    („adres” → „adresów”, „wątk” → „wątki”) jest w porządku — rejestr używa
    rdzeni świadomie.
    """
    if len(wzorzec) > 4:
        return None
    trafienia = list(re.finditer(re.escape(wzorzec), body))
    if not trafienia:
        return None
    for m in trafienia:
        # tylko na POCZĄTKU wyrazu; trafienie w środku to klasa B1
        if m.start() > 0 and body[m.start() - 1].isalnum():
            continue
        b = m.end()
        while b < len(body) and body[b].isalnum():
            b += 1
        ogon = body[m.end():b]
        if not ogon or ogon in KONCOWKI:
            return None       # stoi samodzielnie albo to odmiana — OK
        # derywat czasownikowy/rzeczownikowy od tego samego rdzenia
        # („back” → „backward”, „usun” → „usuniecie”, „test” → „testowanie”)
        # to NIE jest inne znaczenie — rejestr używa rdzeni świadomie.
        if ogon.startswith(DERYWATY):
            return None
        if len(ogon) >= 4:
            return body[max(0, m.start() - 8):b]
    return None


def _bez_granicy_slowa(wzorzec: str, body: str) -> str | None:
    """Czy wzorzec trafił W ŚRODKU dłuższego słowa/liczby — jak `ub` w „lub”.

    To ta sama klasa błędu, którą wcześniej usunięto z danych (`tekst` w
    „kontekst”). Dla wzorca jednosłownego wymagamy, aby przynajmniej JEDNO
    jego wystąpienie stało na granicy słowa; jeśli wszystkie są wewnątrz
    dłuższego ciągu liter/cyfr, trafienie jest przypadkowe.
    """
    # TYLKO bardzo krótkie wzorce. „wątk” w „wątki” albo „adres” w „adresów”
    # to ZAMIERZONE rdzeniowanie (tak działa rejestr) — nie fałszywy alarm.
    if not re.fullmatch(r"[a-z0-9_]{2,3}", wzorzec):
        return None
    for m in re.finditer(re.escape(wzorzec), body):
        przed = body[m.start() - 1] if m.start() > 0 else " "
        po = body[m.end()] if m.end() < len(body) else " "
        if not (przed.isalnum() or przed == "_") and not (po.isalnum() or po == "_"):
            return None  # stoi samodzielnie — trafienie poprawne
    pierwsze = re.search(re.escape(wzorzec), body)
    if not pierwsze:
        return None
    a, b = max(0, pierwsze.start() - 15), pierwsze.end() + 15
    return body[a:b]


PRZELACZNIK = re.compile(r"^-{1,2}[a-z0-9]{1,8}$")


def _nazwa_z_promptu(alts: list[str], prompt: str) -> str | None:
    """Grupa zaliczana przez NAZWANIE elementu, który stoi w treści pytania.

    Zmierzone na `stat-hard-6-przedzial`: miał grupę `["(b)", "interpretacja b"]`
    — punkt dostawał model, który (B) **odrzucał**, bo litera stała w odpowiedzi.
    `narzedzia-h-ssh-agent-forward` miał grupę `["-a", "bez -a"]` — punkt za samo
    wspomnienie flagi, niezależnie od tego, czy zaleca jej wyłączenie.

    Sygnał: wzorzec jest KRÓTKI, stoi DOSŁOWNIE w pytaniu, a w tej samej grupie
    obok są frazy „rozwiązaniowe” (bez/nie/wyłącz) — czyli grupa miesza objaw
    z rozwiązaniem. Sama etykieta (`-a`, `(b)`, `no`) nie dowodzi odpowiedzi.
    """
    p = prompt
    for a in alts:
        na = _norm(a)
        if not (1 < len(na) <= 24) or na not in p:
            continue
        # MIESZANIE OBJAWU Z ROZWIĄZANIEM: obok etykiety stoi fraza „zrób inaczej”
        # (bez/nie/wyłącz) — wtedy sama etykieta zalicza grupę, cokolwiek model radzi.
        rozw = any(
            any(z in _norm(o) for z in ("bez ", "wyłącz", "wylacz", "no-", "unikaj", "off", "ogranicz"))
            for o in alts if o != a
        )
        # albo wzorzec to SAM PRZEŁĄCZNIK / LITERA WYBORU — nie pojęcie
        etykieta = bool(PRZELACZNIK.fullmatch(na)) or bool(re.fullmatch(r"\(?[a-d]\)?", na))
        if rozw or etykieta:
            return a
    return None


def _kontekst_zdania(body: str, poz: int) -> str:
    """Tekst od początku zdania do pozycji trafienia."""
    poczatek = 0
    for m in KONIEC_ZDANIA.finditer(body, 0, poz):
        poczatek = m.end()
    return body[poczatek:poz]


ZASIEG_PRZECZENIA = 28


def _przeczenie(body: str, poz: int, wzorzec: str = "") -> str | None:
    """Zaprzeczenie TUŻ przed trafieniem — nie gdzieś w długim zdaniu.

    Dwa warunki, oba wymagane:
      * wzorzec SAM nie zawiera zaprzeczenia („nie błąd” w „nie jest
        koniecznie błąd” to poprawna odpowiedź, nie fałszywy pozytyw),
      * zaprzeczenie jest w promieniu 28 znaków, bez przejścia przez przecinek
        ani koniec zdania („nie trzeba czytać kostki”, nie „…nie…, …czytania kostki”).
    """
    if any(p.strip() in wzorzec for p in PRZECZENIA):
        return None
    okno = _kontekst_zdania(body, poz)[-ZASIEG_PRZECZENIA:]
    if "," in okno:
        okno = okno[okno.rfind(",") + 1:]
    for p in PRZECZENIA:
        # granica słowa: „pobieranie ” NIE jest zaprzeczeniem „nie ”
        if re.search(r"(?<![a-ząćęłńóśźż])" + re.escape(p.strip()) + r"(?![a-ząćęłńóśźż])", okno):
            return p
    return None


@dataclass
class Wpis:
    run: str
    key: str
    domain: str
    level: int
    score: float
    prog: float
    answer_len: int
    grup: int
    trafionych: int
    fałszywe_negatywy: list[str] = field(default_factory=list)
    fałszywe_pozytywy: list[str] = field(default_factory=list)
    uwagi: list[str] = field(default_factory=list)

    @property
    def zaliczyl(self) -> bool:
        return self.score >= self.prog

    @property
    def zmiana_fp(self) -> bool:
        """Czy po odjęciu podejrzanych trafień spadłby poniżej progu."""
        return self.zaliczyl and (self.trafionych - len(self.fałszywe_pozytywy)) < self.prog * self.grup

    @property
    def zmiana_fn(self) -> bool:
        """Czy po dodaniu podejrzanych nietrafień wzrósłby powyżej progu."""
        return (not self.zaliczyl) and (self.trafionych + len(self.fałszywe_negatywy)) >= self.prog * self.grup


def analizuj(run: str, task, rec: dict, prog: float) -> Wpis | None:
    ew = getattr(task, "evaluator", None)
    if ew is None or not hasattr(ew, "requires"):
        return None
    body = _norm(rec.get("answer") or "")
    prompt = _norm(task.prompt or "")
    traf_all = []
    for alts in ew.requires:
        hit = next((a for a in alts if trafienie(a, body)), None)
        traf_all.append(hit)
    w = Wpis(run=run, key=task.key, domain=task.domain, level=int(task.level or 0),
             score=float(rec.get("score") or 0.0), prog=prog, answer_len=len(body),
             grup=len(ew.requires), trafionych=sum(1 for h in traf_all if h))
    if len(body) < 3:
        if w.zaliczyl:
            w.uwagi.append("zaliczone przy pustej odpowiedzi")
        return w

    for alts, hit in zip(ew.requires, traf_all):
        if hit is None:
            # A1/A2 — te same słowa inną końcówką lub w innej kolejności
            for a in alts:
                norm_a = _norm(a)
                if norm_a == _norm(alts[0]) and len(_slowa(norm_a)) < 2:
                    continue
                tresciowe = [x for x in _slowa(norm_a) if len(x) >= MIN_DL_SLOWA]
                if len(tresciowe) >= 2 and _fraza_po_rdzeniach(norm_a, body):
                    w.fałszywe_negatywy.append(
                        f"[A] grupa '{alts[0]}': fraza '{a}' nie trafiła dosłownie, "
                        f"ale jej słowa są w odpowiedzi (odmiana/kolejność)")
                    break
        else:
            norm_t = _norm(hit)
            kolizja = _kolizja_z_przedrostkiem(norm_t, body)
            obce = _obce_znaczenie(norm_t, body)
            if kolizja:
                w.fałszywe_pozytywy.append(
                    f"[B6] grupa '{alts[0]}': '{hit}' trafia w wyraz z przedrostkiem przeczącym — „{kolizja}”")
            elif obce:
                w.fałszywe_pozytywy.append(
                    f"[B7] grupa '{alts[0]}': '{hit}' trafia w wyraz o innym znaczeniu — „…{obce}…”")
            elif _bez_granicy_slowa(norm_t, body):
                # B1 — wzorzec trafia W ŚRODKU innego słowa
                w.fałszywe_pozytywy.append(
                    f"[B1] grupa '{alts[0]}': '{hit}' trafia w środku słowa — „…{_bez_granicy_slowa(norm_t, body)}…”")
            elif norm_t in GENERYCZNE:
                w.fałszywe_pozytywy.append(
                    f"[B3] grupa '{alts[0]}' zaliczona przez słowo generyczne '{hit}'")
            else:
                nazwa = _nazwa_z_promptu(alts, prompt)
                if nazwa and _norm(nazwa) == norm_t:
                    w.fałszywe_pozytywy.append(
                        f"[B8] grupa '{alts[0]}' zaliczona przez NAZWANIE elementu z pytania "
                        f"('{hit}') — nie przez rozwiązanie")
                    continue
                z_promptu = _synonim_z_promptu(alts, prompt)
                if z_promptu and _norm(z_promptu) == norm_t:
                    w.fałszywe_pozytywy.append(
                        f"[B5] grupa '{alts[0]}' zaliczona przez synonim '{hit}' przepisany z pytania")
                    continue
                poz = body.find(norm_t)
                if poz >= 0:
                    p = _przeczenie(body, poz, norm_t)
                    if p:
                        w.fałszywe_pozytywy.append(
                            f"[B4] grupa '{alts[0]}': '{hit}' trafiło w przeczeniu "
                            f"(„…{_kontekst_zdania(body, poz)[-45:]}{hit}…”, zaprzeczenie: '{p.strip()}')")

    # C — tanie punkty
    if w.zaliczyl and w.score >= 0.99 and w.answer_len < 250 and w.level >= 4:
        w.uwagi.append(f"[C] pełny punkt za {w.answer_len} znaków na poziomie {w.level}")
    return w


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", action="append", required=True)
    ap.add_argument("--model", type=int, default=None)
    ap.add_argument("--json", default=None)
    ap.add_argument("--prog", type=float, default=2 / 3)
    ap.add_argument("--pokaz", type=int, default=20)
    args = ap.parse_args()

    zadania = {t.key: t for t in get_tasks()}
    wpisy: list[Wpis] = []
    for ścieżka in args.run:
        dane = json.load(open(ścieżka, encoding="utf-8"))
        for i, m in enumerate(dane.get("models", [])):
            if args.model is not None and i != args.model:
                continue
            for rec in (m.get("quality") or {}).get("tasks", []):
                t = zadania.get(rec.get("key"))
                if not t:
                    continue
                w = analizuj(os.path.basename(ścieżka), t, rec, args.prog)
                if w:
                    wpisy.append(w)

    grup = sum(w.grup for w in wpisy)
    traf = sum(w.trafionych for w in wpisy)
    print(f"Odpowiedzi z kryteriami grupowymi: {len(wpisy)}")
    print(f"Grup kryteriów: {grup} | trafionych {traf} ({100*traf/max(1,grup):.1f}%) | nietrafionych {grup-traf}\n")

    fn = [w for w in wpisy if w.fałszywe_negatywy]
    fp = [w for w in wpisy if w.fałszywe_pozytywy]
    fn_zm = [w for w in fn if w.zmiana_fn]
    fp_zm = [w for w in fp if w.zmiana_fp]
    print(f"A. odpowiedzi z fałszywym negatywem: {len(fn)} "
          f"({sum(len(w.fałszywe_negatywy) for w in fn)} grup) — z tego zmienia zaliczenie: {len(fn_zm)}")
    print(f"B. odpowiedzi z fałszywym pozytywem: {len(fp)} "
          f"({sum(len(w.fałszywe_pozytywy) for w in fp)} grup) — z tego zmienia zaliczenie: {len(fp_zm)}")
    print(f"C. tanie punkty: {len([w for w in wpisy if w.uwagi])}\n")

    for etykieta, zbior, pole in (("A (za sztywne)", fn_zm, "fałszywe_negatywy"),
                                  ("B (za luźne)", fp_zm, "fałszywe_pozytywy")):
        c = Counter(w.domain for w in zbior)
        if c:
            print(f"{etykieta}: dziedziny — " + ", ".join(f"{k} {v}" for k, v in c.most_common(8)))
    print()

    for etykieta, zbior, pole in (("B", fp_zm, "fałszywe_pozytywy"), ("A", fn_zm, "fałszywe_negatywy")):
        print(f"=== {etykieta}: zmieniające zaliczenie — {len(zbior)} (pokazuję {args.pokaz}) ===")
        for w in zbior[:args.pokaz]:
            print(f"  {w.key} [L{w.level}] score={w.score:.2f} grup={w.grup} traf={w.trafionych} odp={w.answer_len} zn.")
            for u in getattr(w, pole)[:2]:
                print(f"      {u}")
        print()

    # ranking zadań: ile odpowiedzi traci/zyskuje przez kryterium
    print("=== Zadania najczęściej dotknięte (do poprawy kryteriów) ===")
    a_cnt = Counter(w.key for w in fn)
    b_cnt = Counter(w.key for w in fp)
    for k, n in a_cnt.most_common(12):
        print(f"  A  {k}: {n} odpowiedzi")
    for k, n in b_cnt.most_common(12):
        print(f"  B  {k}: {n} odpowiedzi")

    if args.json:
        out = {
            "odpowiedzi": len(wpisy), "grup": grup, "trafionych": traf,
            "a_wszystkie": [w.__dict__ for w in fn],
            "a_zmienia_zaliczenie": [w.__dict__ for w in fn_zm],
            "b_wszystkie": [w.__dict__ for w in fp],
            "b_zmienia_zaliczenie": [w.__dict__ for w in fp_zm],
            "c_tanie": [w.__dict__ for w in wpisy if w.uwagi],
        }
        json.dump(out, open(args.json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(f"\nZapisano: {args.json}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
