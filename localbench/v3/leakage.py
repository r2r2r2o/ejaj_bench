"""Sonda przecieku i deklaracje: wyłącznie diagnostyka interfejsu."""
from __future__ import annotations
import json
import re
from typing import Any, TYPE_CHECKING
from .numeric_overlap import numeric_overlap
if TYPE_CHECKING:
    from .spec import TaskSpec

STOP = frozenset({
    "sie", "się", "jest", "dla", "oraz", "aby", "jak", "nie", "tak", "że",
    "czy", "przez", "który", "która", "tego", "tej", "wynik", "odpowiedz",
    "odpowiedź", "podaj", "string", "int", "float", "bool", "type", "object",
    "properties", "required", "max_chars", "pewnosc",
})


def _tokeny(s: str) -> set[str]:
    return {t for t in re.findall(r"[\wąćęłńóśźż]{4,}", (s or "").lower())
            if t not in STOP}


def _usun_dane_wejsciowe(prompt: str) -> str:
    """Bloki kodu w treści zadania to DANE, nie podpowiedź odpowiedzi."""
    return re.sub(r"```.*?```", "", prompt or "", flags=re.S)


# A19: JAWNE deklaracje tokenow odpowiedzi, osadzone pojedynczo podczas
# inspekcji 65 zadan flagowanych (notatka A19_INSPEKCJA_LEAKAGE.md w archiwum v3).
# Swiadomie NIE wyprowadzamy ich z `expect`: dla wiekszosci taskow jest to
# rubryka/etykieta formatu, a nie odpowiedz. Puste wjscie = brak deklaracji,
# co jest stanem jawnym (zadeklarowanych_tokenow=0), nie "sonda wylaczona".
LEAKAGE_DECLARATIONS: dict[str, tuple[str, ...]] = {
    "instr-3-slowa": ("niebieskie",),
    "mat-suma-gaussa": ("5050",),
    "edge-big-int": ("2568",),
    "basic-stolica-francji": ("paryż",),
    "crypto-vigenere": ("lxfopvefrnhr",),
}

# B20: KSZTALT odpowiedzi jako dane deklaratywne. Nie jest to wynik modelu,
# lecz klasyfikacja wyprowadzona wylacznie z `kind`, `answer_schema.typ` oraz
# struktury `expect`. Zamrozone, powtarzalne, falsyfikowalne.
KSZTALTY = frozenset({"kod", "liczba", "obiekt", "wielopolowe", "tekst"})
_LICZBA_RE = re.compile(r"\d+(?:[.,]\d+)?")
_NUMERIC_RE = re.compile(r"\d+(?:\.\d+)?")


def _liczby(s: str) -> list[str]:
    """Fragmenty cyfr (przecinek -> kropka), bez znaku i notacji wykładniczej.

    To nie jest parser liczb: 14 i −14 dają ten sam fragment, a 1e3 dwa.
    Zbieżność nie rozstrzyga znaczenia ani faktycznego przecieku (A347).
    """
    return [x.replace(",", ".") for x in _LICZBA_RE.findall(s or "")]


def _liczby_wartosci_schema(schema: Any) -> set[str]:
    """Literały w wartościach schematu, oprócz strukturalnego limitu długości.

    To heurystyka sygnalizacyjna, nie rozumienie semantyczne. Klucze i wartość
    `max_chars` nie są odpowiedzią tylko dlatego, że zawierają tę samą liczbę.
    `json.dumps` w sondzie i tak wymaga acyklicznego schematu.
    """
    found: set[str] = set()
    stack = [schema]
    while stack:
        item = stack.pop()
        if isinstance(item, dict):
            stack.extend(v for k, v in item.items() if k != "max_chars")
        elif isinstance(item, (list, tuple)):
            stack.extend(item)
        elif isinstance(item, str):
            found.update(_liczby(item))
        elif not isinstance(item, bool) and isinstance(item, (int, float)):
            found.update(_liczby(str(item)))
    return found


_ZAKAZANE_POLA_SCHEMA = frozenset({
    "example", "examples", "default", "const", "przyklad", "przykład",
    "przyklady", "przykłady", "wartosc_domyslna", "wartość_domyślna",
})
_SCHEMA_MAPY_NAZW = frozenset({"properties", "patternProperties", "$defs", "definitions", "dependentSchemas"})


def _schema_ma_zakazane_pola(schema: Any) -> bool:
    """Wykrywa znane słowa kluczowe, nie nazwy pól w mapie `properties`."""
    stack = [schema]
    while stack:
        item = stack.pop()
        if isinstance(item, dict):
            for key, value in item.items():
                if isinstance(key, str) and key.casefold() in _ZAKAZANE_POLA_SCHEMA:
                    return True
                # W tych mapach klucze są nazwami, a nie słowami schematu.
                if key in _SCHEMA_MAPY_NAZW and isinstance(value, dict):
                    stack.extend(value.values())
                else:
                    stack.append(value)
        elif isinstance(item, (list, tuple)):
            stack.extend(item)
    return False


def _podpis(s: str) -> str:
    """B20 cz.2: podpis odpowiedzi odporny na separatory i wielkosc liter.

    Dla odpowiedzi relacyjnych (`Celina / Dominik`, `A: lotr, B: rycerz`)
    tokeny sa jednoczesnie DANYMI wejsciowymi, wiec przecinanie zbiorow
    dawalo falszywe alarmy (A19). Wlasciwym sygnalem jest uporzadkowany,
    ciagly podpis calej odpowiedzi — nie pojedyncze slowa.
    """
    return re.sub(r"[^\w]", "", (s or "").lower())


def _odpowiedz_numeryczna(task: Any) -> float | None:
    """Odpowiedz ewaluatora numerycznego, jesli dostepna.

    `has_num` zapisuje `.expected` wprost na domknieciu; pusty `.expected`
    traktujemy jako brak. Zamknieta liczba falszywa (bool) odrzucona.
    """
    ev = getattr(task, "evaluator", None)
    val = getattr(ev, "expected", None)
    if val is None:
        try:
            fv = getattr(ev, "__code__", None) and ev.__code__.co_freevars
            if fv and "expected" in fv:
                val = ev.__closure__[fv.index("expected")].cell_contents
        except Exception:
            val = None
    if isinstance(val, bool):
        return None
    try:
        return float(val)
    except (TypeError, ValueError):
        return None


def _literal_liczby(x: float) -> str:
    """Fragment porownywalny z rekordami `_liczby` (bez znaku, bez wykladnika)."""
    v = abs(x)
    if v == int(v) and v < 1e16:
        return str(int(v))
    return f"{v:g}"


def deklaracje_dla(task: Any, ksztalt: str, prompt: str) -> tuple[str, ...]:
    """Jawne deklaracje: 5 recznych (A19) + straz liczbowa z ODPOWIEDZI ewaluatora.

    `liczba`: programy w rodzaju `has_num` znaja oczekiwana odpowiedz lepiej niz
    kolejnosc liczb w `expect` (ktory czesto prowadzi od danych do wyniku albo
    od kroku posredniego). Deklarujemy fragment tej odpowiedzi, jesli go nie ma w
    prompcie; w przeciwnym razie albo przy braku introspekacji zachowujemy poprzednie
    heurystyczne zachowanie (pierwsza niewidoczna liczba z `expect`).
    To NIE jest trwala straz przyszlych edycji: po dodaniu liczby do promptu
    deklaracja moze zniknac albo zostac nadana ponownie przy zmianie ewaluatora.
    Sama obecnosc liczby nie dowodzi wycieku, moze byc danymi (A344/A345).
    """
    out = list(LEAKAGE_DECLARATIONS.get(str(getattr(task, "key", "") or ""), ()))
    if ksztalt == "liczba":
        w_prompcie = set(_liczby(prompt))
        wybrana = None
        exp = _odpowiedz_numeryczna(task)
        if exp is not None:
            lit = _literal_liczby(exp)
            if lit not in w_prompcie:
                wybrana = lit
        if wybrana is None:
            ukryte = [x for x in _liczby(str(getattr(task, "expect", "") or ""))
                      if x not in w_prompcie]
            if ukryte:
                wybrana = ukryte[0]
        if wybrana is not None:
            out.append(wybrana)
    return tuple(sorted(set(out)))


def leakage_probe(spec: TaskSpec) -> dict:
    """Czy format NIE zdradza odpowiedzi. Wymaga JAWNEJ deklaracji.

    A19: usunieto automatyczne dopisywanie tokenow z krotkiego `expected`
    do zbioru zakazow. Byl to dokladnie ten heuristiczny blad, ktory
    wczesniej dawal 1592/1041 falszywych alarmow: dla 65 zadan `expect`
    jest etykieta formatu, dana wejsciowa lub rubryka, wiec przecinanie
    jej tokenow z promptem flagowalo zwykly opis zadania.

    Trzy sygnaly, wszystkie jawne i falsyfikowalne:
      1. `forbidden_in_prompt` -- recznie osadzone tokeny odpowiedzi,
      2. `enum`/`allowed`/przyklady w `answer_schema`,
      3. doslowny, autorytatywny wzorzec (`solution`) wklejony w prompt.
    Bloki kodu w promptcie sa DANYMI i sa usuwane przed porownaniem.
    """
    widoczne = _usun_dane_wejsciowe(spec.prompt) + " " + json.dumps(
        spec.answer_schema, ensure_ascii=False)
    tok_wid = _tokeny(widoczne)
    zadeklarowane = set(_tokeny(" ".join(spec.forbidden_in_prompt)))
    # Kolizja zadeklarowanego słowa z blokiem może być zwykłą daną wejściową.
    # Liczymy ją osobno; nie dowodzi ani wycieku, ani jego braku i nie zmienia
    # historycznej decyzji `czysty`. Ten sam token liczymy najwyżej raz.
    bloki = re.findall(r"```.*?```", spec.prompt or "", flags=re.S)
    deklaracje_w_blokach = zadeklarowane & _tokeny(" ".join(bloki))
    przecieki = set(tok_wid & zadeklarowane)
    # B20: dla ksztaltu `liczba` porownujemy LITERALY LICZBOWE, nie tokeny.
    # Krotka liczba moze trafic takze do wartosci schematu; dlugosc max_chars
    # jest strukturalnym limitem, nie automatycznie podpowiedzia odpowiedzi.
    if spec.leakage_shape == "liczba":
        liczby_wid = set(_liczby(spec.prompt)) | _liczby_wartosci_schema(spec.answer_schema)
        przecieki |= {z for z in spec.forbidden_in_prompt if z in liczby_wid}
    przecieki = sorted(przecieki)
    schema = json.dumps(spec.answer_schema, ensure_ascii=False).lower()
    enum = any(k in schema for k in ("enum", "allowed", "dozwolone", "opcje", "|"))
    zakazane_pola = _schema_ma_zakazane_pola(spec.answer_schema)
    task = spec.legacy_task
    ref = str(getattr(task, "solution", None) or getattr(task, "expect", None)
              or spec.expected or "")
    # Ochrona przed artefaktami typu expect="B"/"6"/"Tak", ktore sa podciagiem
    # dowolnego slowa w promptcie. Krotkie odpowiedzi sa chronione deklaracja.
    doslownie = len(ref.strip()) >= 8 and ref.lower() in widoczne.lower()
    # B20 cz.2: podpis calej odpowiedzi w SUROWYM prompcie (takze w blokach
    # kodu). Ochrona przed artefaktami expect="B"/"6"/"Tak" przez prog 8.
    # Porownujemy zarowno krotka odpowiedz kanoniczna, jak i autorytatywny
    # wzorzec, bo dla `kod` expect bywa tylko rubryka.
    exp = str(getattr(task, "expect", "") or spec.expected or "")
    podpis_promptu = _podpis(spec.prompt)
    sygnatura = any(
        len(_podpis(kandydat)) >= 8 and _podpis(kandydat) in podpis_promptu
        for kandydat in (exp, ref))
    return {
        "czysty": not przecieki and not enum and not zakazane_pola and not doslownie and not sygnatura,
        "przecieki": przecieki[:8],
        "schema_z_enum": enum,
        "schema_z_zakazanymi_polami": zakazane_pola,
        "zadeklarowanych_tokenow": len(zadeklarowane),
        "deklaracje_w_blokach_count": len(deklaracje_w_blokach),
        "zadeklarowane_numeric_count": sum(
            1 for z in spec.forbidden_in_prompt if _NUMERIC_RE.fullmatch(z)),
        # Osobna wskazówka do przeglądu; nie wpływa na `czysty`.
        **({"zbieznosc_numeryczna": numeric_overlap(spec.prompt, spec.numeric_expected)}
           if spec.leakage_shape == "liczba" else {}),
        "ksztalt": spec.leakage_shape,
        "prompt_zawiera_expected": bool(doslownie),
        "sygnatura_w_prompcie": bool(sygnatura),
        "zasada": ("jawna deklaracja (slowna + liczbowa wg ksztaltu) + "
                   "podpis odpowiedzi wg ksztaltu + answer_schema tylko "
                   "ksztalt + zakaz doslownego wzorca"),
    }
