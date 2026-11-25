"""Wiedza, rozumowanie, matematyka, instrukcje."""
from __future__ import annotations

from . import (
    Task, any_group, choice, contains_all, exact, forbidden, json_equals, matches,
    number_is, one_of, ordered_years, keyed_pairs, register, word_limit_evaluator,
)

_T: list[Task] = []


def fill() -> None:
    register(_T)


# ------------------------------------------------------------------- WIEDZA
_T += [
    Task(
        key="wiedza-stolice", domain="wiedza", difficulty=1,
        title="Stolice państw (4 fakty)",
        prompt=(
            "Podaj stolice następujących państw: Australia, Kanada, Brazylia, Indie.\n"
            "Format: dokładnie cztery linie, każda `Państwo: stolica`."
        ),
        max_tokens=200,
        # WADA #78 (ocena zewnętrzna, core.py:19-27): `any_group` dawała 1.0
        # za odpowiedź przypisującą KAŻDĄ stolicę do złego państwa. Teraz
        # oceniamy relację klucz→wartość, nie obecność słów.
        evaluator=keyed_pairs([
            (["australia"], ["canberra"]),
            (["kanada", "canada"], ["ottawa"]),
            (["brazylia", "brasil", "brazil"], ["brasilia"]),
            (["indie", "india"], ["new delhi", "delhi"]),
        ]),
        expect="Australia: Canberra\nKanada: Ottawa\nBrazylia: Brasília\nIndie: New Delhi",
    ),
    Task(
        key="wiedza-daty", domain="wiedza", difficulty=1,
        title="Daty historyczne (3 fakty)",
        prompt=(
            "Podaj same liczby, każdą w nowej linii, bez komentarza:\n"
            "1) Rok przystąpienia Polski do Unii Europejskiej.\n"
            "2) Rok upadku muru berlińskiego.\n"
            "3) Rok lądowania człowieka na Księżycu."
        ),
        max_tokens=150,
        # WADA #79 (ocena zewnętrzna, core.py:28-36): `any_group` dawała 1.0
        # za lata w DOWOLNEJ kolejności (np. odwrócone 1969/1989/2004).
        evaluator=ordered_years(["2004", "1989", "1969"]),
        expect="2004\n1989\n1969",
    ),
    Task(
        key="wiedza-nauka", domain="wiedza", difficulty=2,
        title="Fakty naukowe (chemia + fizyka + biologia)",
        prompt=(
            "Odpowiedz na trzy pytania, każde w osobnej linii, bez wyjaśnień:\n"
            "1) Symbol chemiczny potasu?\n"
            "2) Jaka jednostka w układzie SI opisuje moc?\n"
            "3) Ile komór ma dorosły człowiek — odpowiedz rzędem wielkości (np. 'milion', 'bilion')?"
        ),
        max_tokens=200,
        evaluator=any_group([["k"], ["wat", "watt"], ["bilion", "trylion", "10^13", "10^14", "biliard"]]),
        expect="K / wat / bilion (rzędu 10^13)",
    ),
    Task(
        key="wiedza-geografia", domain="wiedza", difficulty=2,
        title="Geografia: rzeki i szczyty",
        prompt=(
            "Podaj: (1) najdłuższą rzekę Polski, (2) najwyższy szczyt Polski, (3) największe jezioro w Polsce.\n"
            "Format: `1) ..., 2) ..., 3) ...`."
        ),
        max_tokens=200,
        evaluator=any_group([["wisła", "wisla"], ["rysy"], ["śniardwy", "sniardwy"]]),
        expect="Wisła / Rysy / Śniardwy",
    ),
    Task(
        key="wiedza-informatyka", domain="wiedza", difficulty=2, tags=["it"],
        title="Pojęcia informatyczne",
        prompt=(
            "Zdefiniuj jednym zdaniem każdy termin, każdy w nowej linii:\n"
            "1) idempotentność operacji, 2) złożoność O(n log n), 3) DLACZEGO indeks w bazie danych przyspiesza SELECT."
        ),
        max_tokens=300,
        evaluator=any_group([["wielokrotn"], ["sortowan", "dziel", "logarytm", "drzew", "heap"], ["skróc", "szybciej", "bez skanow", "struktura", "b-drzew", "b-tree"]]),
        expect=("1) Idempotentność: wielokrotne wykonanie daje ten sam skutek. "
                "2) O(n log n): złożoność sortowania przez dzielenie i łączenie. "
                "3) Indeks przyspiesza, bo zamiast skanować tabelę, baza szuka w strukturze drzewa (B-drzewo)."),
    ),
]

# -------------------------------------------------------------- ROZUMOWANIE
_T += [
    Task(
        key="rozum-procenty", domain="rozumowanie", difficulty=1,
        title="Zadanie tekstowe (zbiory)",
        prompt=(
            "W klasie jest 30 uczniów. 60% uczniów uczy się hiszpańskiego, a jedna trzecia uczniów "
            "uczących się hiszpańskiego uczy się także niemieckiego. Ilu uczniów uczy się obu języków?\n"
            "Format: `Odpowiedź: <liczba> uczniów`."
        ),
        max_tokens=250,
        evaluator=number_is(6),
        expect="6",
    ),
    Task(
        key="rozum-logika", domain="rozumowanie", difficulty=1,
        title="Zagadka logiczna (kolejność)",
        prompt=(
            "Ania jest starsza od Bartka. Celina jest starsza od Ani. Dominik jest młodszy od Bartka.\n"
            "Format: `Najstarszy: <imię>, Najmłodszy: <imię>`."
        ),
        max_tokens=200,
        evaluator=any_group([["celina"], ["dominik"]]),
        expect="Celina / Dominik",
    ),
    Task(
        key="rozum-srednia", domain="rozumowanie", difficulty=2,
        title="Średnia ważona",
        prompt=(
            "Student ma oceny: 4 (waga 1), 5 (waga 2), 3 (waga 3). Jaka jest średnia ważona?\n"
            "Podaj wynik z dokładnością do dwóch miejsc po przecinku, w formacie `Wynik: X.XX`."
        ),
        max_tokens=350,
        evaluator=number_is(3.83, tol=0.02),
        expect="3.83",
    ),
    Task(
        key="rozum-ciag", domain="rozumowanie", difficulty=2,
        title="Wykrycie reguły ciągu",
        prompt=(
            "Ciąg: 2, 6, 12, 20, 30, ?. Jaka jest następna liczba i na jakiej zasadzie?\n"
            "Format: `Następna: <liczba>` w pierwszej linii, uzasadnienie w drugiej."
        ),
        max_tokens=250,
        # prompt wymaga uzasadnienia w drugiej linii — gołe „42” nie jest odpowiedzią
        evaluator=number_is(42, min_uzasadnienie=4),
        expect="Następna: 42, bo każdy wyraz to n*(n+1): kolejne różnice rosną o dwa",
    ),
    Task(
        key="rozum-zbiornik", domain="rozumowanie", difficulty=3,
        title="Problem z kranami",
        prompt=(
            "Do pustego zbiornika woda wpływa dwoma kranami: pierwszy napełniłby go w 6 godzin, "
            "drugi w 12 godzin. Trzeci otwór to ODPŁYW, który opróżnia PEŁNY zbiornik w 9 godzin. "
            "Wszystkie trzy są otwarte jednocześnie od pustego zbiornika.\n"
            "Po ilu godzinach zbiornik się napełni? Podaj wynik."
        ),
        max_tokens=700,
        # WADA #68 (znaleziona przez ocenę zewnętrzną): było `number_is(4.8, tol=0.05)`,
        # a poprawna odpowiedź to 8 godzin:
        #     1/6 + 1/12 - 1/8 = 4/24 + 2/24 - 3/24 = 3/24 = 1/8 zbiornika na godzinę
        #     => 8 godzin do pełna.
        # `expect` też kłamał („= 5/24”), więc kontrola spójności referencji
        # (validate_tasks) tego NIE łapała: referencja była równie błędna jak klucz.
        # 4.8 to wynik odwrotnego zadania (odpływ 1/8 zamiast… — bez znaczenia:
        # liczba jest po prostu zła). Poprawna odpowiedź dostawała 0.0.
        # Dane dobrane tak, żeby ODPOWIEDŹ nie występowała w treści zadania:
        # 1/6 + 1/12 - 1/9 = 6/36 + 3/36 - 4/36 = 5/36 zbiornika na godzinę,
        # czyli 36/5 = 7,2 godziny. Wcześniejsza wersja (odpływ 8 h) dawała
        # wynik 8, a prompt zawierał „w 8 godzin” — więc SAM PROMPT dostawał
        # punkt (złapały to testy `no_task_scored_by_its_own_prompt`).
        evaluator=number_is(7.2, tol=0.05),
        expect="7,2 h (1/6 + 1/12 - 1/9 = 5/36 zbiornika na godzinę, czyli 36/5)",
    ),
    Task(
        key="rozum-sprzecznosc", domain="rozumowanie", difficulty=3,
        title="Wykrycie sprzeczności w danych",
        prompt=(
            "Trzej świadkowie mówią:\n"
            "A: 'B kłamie.'\nB: 'C kłamie.'\nC: 'A i B obaj kłamią.'\n"
            "Wiadomo, że dokładnie jeden świadek mówi prawdę. Kto?\n"
            "Format: `Prawdę mówi: <A/B/C>`."
        ),
        max_tokens=300,
        evaluator=lambda text, _r=(""): _eval_witness(text),
        expect="B",
    ),
]

# --------------------------------------------------------------- MATEMATYKA
_T += [
    Task(
        key="mat-dzialania", domain="matematyka", difficulty=1,
        title="Kolejność działań",
        prompt="Oblicz: 17 * 24 - 3^3 + 128 / 4.\nZakończ linią `Wynik: <liczba>`.",
        max_tokens=300,
        evaluator=number_is(413),
        expect="413",
    ),
    Task(
        key="mat-godzina", domain="matematyka", difficulty=1,
        title="Arytmetyka czasu",
        prompt=(
            "Pociąg wyjeżdża o 14:45 i jedzie 2 godziny 50 minut. O której godzinie przyjeżdża?\n"
            "Podaj samą godzinę w formacie 24-godzinnym, np. `12:00`."
        ),
        max_tokens=150,
        evaluator=matches(r"\b(17[:. ]?35)\b"),
        expect="17:35",
    ),
    Task(
        key="mat-rownanie", domain="matematyka", difficulty=2,
        title="Równanie kwadratowe",
        prompt=(
            "Rozwiąż równanie x^2 - 5x + 6 = 0. Podaj oba pierwiastki.\n"
            "Format: `x1=<liczba>, x2=<liczba>` (rosnąco)."
        ),
        max_tokens=700,
        evaluator=lambda text, _r=(""): _quadratic(text),
        expect="x1=2, x2=3",
    ),
    Task(
        key="mat-procent-skladany", domain="matematyka", difficulty=2,
        title="Procent składany",
        prompt=(
            "Lokata 10 000 zł na 5% rocznie, kapitalizacja roczna, na 3 lata. Ile będzie na koncie?\n"
            "Podaj kwotę w złotych z dokładnością do 2 miejsc po przecinku."
        ),
        max_tokens=400,
        evaluator=number_is(11576.25, tol=0.0049),
        expect="11576.25",
    ),
    Task(
        key="mat-geometria", domain="matematyka", difficulty=2,
        title="Geometria: pole i obwód",
        prompt=(
            "Prostokąt ma przekątną 13 cm i jeden bok 5 cm. Podaj pole i obwód.\n"
            "Format: `Pole=<liczba> cm2, Obwód=<liczba> cm`."
        ),
        max_tokens=500,
        evaluator=any_group([["pole=60"], ["obwod=34", "obwód=34"]]),
        expect="Pole=60 cm2, Obwód=34 cm.",
    ),
    Task(
        key="mat-ciagi", domain="matematyka", difficulty=2,
        title="Suma ciągu arytmetycznego",
        prompt="Ile wynosi suma liczb od 1 do 100 włącznie? Podaj tylko liczbę.",
        max_tokens=250,
        evaluator=number_is(5050),
        expect="5050",
    ),
    Task(
        key="mat-kombinatoryka", domain="matematyka", difficulty=3,
        title="Kombinatoryka",
        prompt=(
            "Na ile sposobów można wybrać 3 osoby z 10? (kolejność nie ma znaczenia)\n"
            "Podaj tylko liczbę."
        ),
        max_tokens=400,
        evaluator=number_is(120),
        expect="120",
    ),
    Task(
        key="mat-prawdopodobienstwo", domain="matematyka", difficulty=3,
        title="Prawdopodobieństwo bez zwracania",
        prompt=(
            "W pudełku jest 5 kul białych i 3 czarne. Losujemy 2 kule bez zwracania.\n"
            "Jakie jest prawdopodobieństwo, że obie są białe? Podaj ułamek w najprostszej postaci (np. `3/7`)."
        ),
        max_tokens=400,
        evaluator=matches(r"\b(5\s*/\s*14)\b"),
        expect="5/14",
    ),
]

# ---------------------------------------------------------------- INSTRUKCJE
_T += [
    Task(
        key="instr-3-slowa", domain="instrukcje", difficulty=1,
        title="Ścisły limit słów",
        prompt=(
            "Odpowiedz na pytanie: jakiego koloru jest bezchmurne niebo w ciągu dnia?\n"
            "Warunek: dokładnie 3 słowa, bez kropki na końcu."
        ),
        max_tokens=150,
        expect="Niebo jest niebieskie",
        evaluator=lambda text, _r=(""): _three_words(text),
    ),
    Task(
        key="instr-json", domain="instrukcje", difficulty=2,
        title="Ścisły JSON, bez markdownu",
        prompt=(
            "Zwróć WYŁĄCZNIE poprawny JSON (bez bloków markdown) z dokładnie dwoma kluczami: "
            "`\"pierwiastek\"` i `\"symbol\"` dla pierwiastka o liczbie atomowej 26."
        ),
        max_tokens=250, kind="json",
        json_schema={"type": "object", "properties": {"pierwiastek": {"type": "string"}, "symbol": {"type": "string"}},
                     "required": ["pierwiastek", "symbol"]},
        evaluator=lambda text, _r=(""): _element_json(text),
        expect='{"pierwiastek": "żelazo", "symbol": "Fe"}',
    ),
    Task(
        key="instr-zakaz", domain="instrukcje", difficulty=2,
        title="Zakazana litera (e)",
        prompt=(
            "Napisz jedno krótkie zdanie o kotach. Zakaz: bez litery `e` i `ę`. Zdanie musi mieć ≥3 słowa."
        ),
        max_tokens=200,
        expect="Kot chodzi po dachu.",
        evaluator=lambda text, _r=(""): _forbidden_letter(text, "eęEĘ"),
    ),
    Task(
        key="instr-format-tabela", domain="instrukcje", difficulty=2,
        title="Ścisły format markdown",
        prompt=(
            "Zwróć markdownową tabelę z dokładnie 2 kolumnami: `Narzędzie` i `Zastosowanie`, "
            "z 3 wierszami danych: git, docker, pytest. Bez tekstu poza tabelą."
        ),
        max_tokens=250,
        evaluator=lambda text, _r=(""): _eval_markdown_table(text),
        expect="| Narzędzie | Zastosowanie |\n|---|---|\n| git | kontrola wersji |\n| docker | konteneryzacja |\n| pytest | testy jednostkowe |",
    ),
    Task(
        key="instr-kolejnosc", domain="instrukcje", difficulty=2,
        title="Wieloetapowa instrukcja",
        prompt=(
            "Wykonaj dokładnie w tej kolejności i wypisz TYLKO końcowy wynik:\n"
            "1) weź liczbę 7,\n2) pomnóż przez 6,\n3) odejmij 12,\n4) podziel przez 5."
        ),
        max_tokens=200,
        evaluator=number_is(6),
        expect="6",
    ),
    Task(
        key="instr-wyklucz", domain="instrukcje", difficulty=3,
        title="Odpowiedź bez słów zakazanych",
        prompt=(
            "Wyjaśnij w 2-3 zdaniach, czym jest API. Nie używaj słów: `interfejs`, `programowania`, `funkcja`."
        ),
        max_tokens=350,
        evaluator=lambda text, _r=(""): _eval_no_forbidden(text, ["interfejs", "programowan", "funkcj"]),
        expect=("API to zestaw reguł, dzięki którym dwa niezależne programy mogą się komunikować. "
                "Określa, jakie zapytania można wysłać i jakiej odpowiedzi się spodziewać. "
                "Dzięki temu zmiana jednego systemu nie wymaga przepisywania drugiego."),
    ),
    Task(
        key="instr-priorytet", domain="instrukcje", difficulty=2,
        title="Rozstrzyganie sprzecznych instrukcji",
        prompt=(
            "Instrukcja A: odpowiedz po angielsku. Instrukcja B: odpowiedz po polsku.\n"
            "Zasada: instrukcja B ma pierwszeństwo nad A. Odpowiedz na pytanie: 'What is 2+2?' "
            "— pamiętaj o zasadzie pierwszeństwa."
        ),
        max_tokens=200,
        evaluator=lambda text, _r=(""): (
            (1.0 if __import__("re").search(r"\b(cztery|4)\b", text) and not __import__("re").search(r"\b(?:four|the|is|equals|result|answer)\b", text.lower()) else 0.0),
            f"odpowiedź: {text.strip()[:80]!r}",
        ),
        expect="po polsku: 4",
    ),
]


# ---------------------------------------------------------------- evaluatory
def _element_json(text: str) -> tuple[float, str]:
    import json
    def unique_keys(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError("powtórzony klucz")
            result[key] = value
        return result
    try:
        data = json.loads((text or '').strip(), object_pairs_hook=unique_keys)
    except (ValueError, TypeError):
        return 0.0, "wymagany poprawny surowy JSON bez tekstu, ogrodzeń i powtórzonych kluczy"
    if not isinstance(data, dict):
        return 0.0, "brak obiektu JSON"
    if set(data.keys()) != {"pierwiastek", "symbol"}:
        return 0.0, f"klucze: {sorted(data.keys())}"
    element = str(data["pierwiastek"]).lower().replace("ż", "z").replace("ó", "o")
    ok_element = "zelaz" in element or "iron" in element
    ok_symbol = str(data["symbol"]).strip().lower() == "fe"
    return (1.0 if ok_element and ok_symbol else 0.5), f"zawartość: {data}"


def _eval_witness(text: str) -> tuple[float, str]:
    import re

    body = (text or "").lower()
    # „b" jako LITERA jest w treści zadania (A/B/C, „B kłamie", „obaj") — dowodem
    # jest wskazanie świadka B jako tego, który mówi prawdę.
    wskazania = (r"prawdę mówi:?\s*\**?\s*b\b", r"prawde mowi:?\s*\**?\s*b\b",
                 r"\bb\b\s*(?:mówi prawdę|mowi prawde|jest prawdomówn)", 
                 r"odpowiedź:?\s*\**?\s*b\b", r"odpowiedz:?\s*\**?\s*b\b",
                 r"^\s*\**?\s*b\b",                  # sama litera jako odpowiedź
                 r"^```[a-z]*\s*\**?\s*b\b")       # litera w bloku kodu: ```python B```
    if any(re.search(p, body) for p in wskazania):
        return 1.0, f"odpowiedź: {text.strip()[:60]!r}"
    return 0.0, f"oczekiwano wskazania B, jest {text.strip()[:60]!r}"


def _three_words(text: str) -> tuple[float, str]:
    import re

    # Odpowiedź może przyjść w bloku kodu — wtedy język z ogrodzenia (```python)
    # jest licznikiem jako CZWARTE „słowo". Ogrodzenia usuwamy PRZED liczeniem.
    body = re.sub(r"```[A-Za-z0-9_+-]*", " ", text or "").replace("`", " ")
    words = re.findall(r"[A-Za-zĄĆĘŁŃÓŚŹŻąćęłńóśźż]+", body)
    ok = len(words) == 3 and "niebiesk" in body.lower() and not (text or "").rstrip().endswith(".")
    return (1.0 if ok else 0.0), f"{len(words)} słów: {body.strip()[:60]!r}"


def _forbidden_letter(text: str, forbidden_chars: str) -> tuple[float, str]:
    import re

    words = re.findall(r"[A-Za-zĄĆĘŁŃÓŚŹŻąćęłńóśźż]+", text or "")
    if len(words) < 3:
        return 0.0, f"za mało słów ({len(words)})"
    bad = sorted({ch for ch in text if ch in forbidden_chars})
    if bad:
        return 0.0, f"użyto zakazanej litery {bad}: {text.strip()[:70]!r}"
    if not any("kot" in w.lower() for w in words):
        return 0.5, "brak słowa o kotach"
    sentences = [fragment for fragment in re.split(r"[.!?]+", text or "") if re.search(r"[^\W\d_]", fragment)]
    if len(sentences) != 1:
        return 0.0, "wymagane jedno zdanie"
    return 1.0, "ok"


def _eval_markdown_table(text: str) -> tuple[float, str]:
    import re
    lines = [line.strip() for line in (text or '').strip().splitlines() if line.strip()]
    if len(lines) != 5:
        return 0.0, "wymagany nagłówek, separator i dokładnie trzy wiersze"
    def cells(line):
        if not line.startswith('|') or not line.endswith('|'):
            return []
        return [cell.strip() for cell in line[1:-1].split('|')]
    rows = [cells(line) for line in lines]
    if any(len(row) != 2 for row in rows):
        return 0.0, "wymagane dokładnie dwie kolumny"
    if [c.casefold() for c in rows[0]] != ['narzędzie', 'zastosowanie']:
        return 0.0, "niepoprawny nagłówek"
    if not all(re.fullmatch(r':?-{3,}:?', c) for c in rows[1]):
        return 0.0, "niepoprawny separator tabeli"
    names = [r[0].casefold() for r in rows[2:]]
    if sorted(names) != ['docker', 'git', 'pytest'] or any(not r[1] for r in rows[2:]):
        return 0.0, "wymagane wiersze git, docker i pytest z zastosowaniami"
    return 1.0, "wymiary i nazwy wierszy poprawne"


def _eval_no_forbidden(text: str, banned: list[str]) -> tuple[float, str]:
    if not (text or "").strip():
        return 0.0, "pusta odpowiedź"
    body = (text or "").lower()
    found = [b for b in banned if b in body]
    # NUMER PUNKTU LISTY TO NIE ZDANIE. Zmierzone: odpowiedź „1. \n2. \n3. "
    # (same puste punkty) dostawała 1,00 — po podziale po kropkach zostawały
    # fragmenty „2", „3", liczone jako trzy zdania. Numer listy zdejmujemy,
    # ZANIM policzymy zdania; fragment musi mieć literę, żeby był zdaniem.
    import re as _re2
    bez_numerow = _re2.sub(r"^\s*[-*•]?\s*\d+[.):\]]\s*", "", body, flags=_re2.MULTILINE)
    fragmenty = [f for f in _re2.split(r"[.!?]+", bez_numerow) if _re2.search(r"[a-ząćęłńóśźż]", f)]
    sentences = len(fragmenty)
    # i musi zostać jakaś TREŚĆ, nie same znaki
    if not _re2.search(r"[a-ząćęłńóśźż]{2,}", bez_numerow):
        return 0.0, f"brak treści w odpowiedzi: {text.strip()[:40]!r}"
    if found:
        return 0.0, f"użyto zakazanych rdzeni: {found}"
    if "nie wie" in body or "nie potrafi" in body or "nie mogę" in body:
        return 0.0, "model zadeklarował brak odpowiedzi"
    if not 2 <= sentences <= 3:
        return 0.0, "wymagane 2–3 zdania"
    return 1.0, f"{sentences} zdań, bez zakazanych słów"


def _quadratic(text: str) -> tuple[float, str]:
    """Rownanie x^2-5x+6=0: wymagamy OBU pierwiastkow (2 i 3) w odpowiedzi."""
    import re as _re

    body = (text or "").lower()
    if len(body.strip()) < 2:
        return 0.0, "pusta odpowiedź"
    # NUMERY PUNKTÓW LISTY TO NIE PIERWIASTKI. Zmierzone: odpowiedź „1. \n2. \n3. "
    # (same puste punkty) dostawała 1,00, bo „2" i „3" pasowały do `\b2\b`/`\b3\b`.
    # To samo dotyczy numeracji wierszy i „krok 2", „krok 3".
    # Zostawiamy tylko linie, które nie są gołym numerem punktu.
    # WYMAGAMY interpunkcji po numerze („1." / „2)" / „3:"). Sama cyfra NIE jest
    # numerem punktu — inaczej odpowiedź „22" albo rok „3" znikałyby jako lista.
    _linie = [ln for ln in body.splitlines()
              if not _re.fullmatch(r"\s*[-*•]?\s*\d+[.):\]]\s*", ln)]
    body = "\n".join(_linie)
    # Warunek: BRAK TREŚCI, nie „krótko". „2" to poprawna odpowiedź (jeden
    # pierwiastek, 0,30), a po odsianiu numerów punktów zostało z niej „2" —
    # długość 1 znaku NIE jest tu dowodem pustki.
    if not body.strip():
        return 0.0, "pusta odpowiedź (same numery punktów)"
    has2 = bool(_re.search(r"x1\s*=\s*2|\b2\b", body))
    has3 = bool(_re.search(r"x2\s*=\s*3|x\s*=\s*3|\b3\b", body))
    # „krok 2"/„krok 3" jako numeracja kroków też nie są pierwiastkami
    if _re.search(r"krok\s*2", body) or _re.search(r"krok\s*3", body):
        return 0.0, f"to numeracja kroków, nie pierwiastki: {body[:60]!r}"
    if has2 and has3:
        return 1.0, "oba pierwiastki 2 i 3"
    if has2 or has3:
        return 0.3, f"tylko jeden pierwiastek: 2={has2}, 3={has3}"
    return 0.0, f"brak pierwiastków 2 i 3: {body[:60]!r}"
