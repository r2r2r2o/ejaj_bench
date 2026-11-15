"""Rozumienie języka polskiego: gramatyka, ortografia, znaczenie, streszczenia, rejestr."""
from __future__ import annotations

import re

from . import Task, any_group, contains_all, matches, register, word_limit_evaluator

_T: list[Task] = []


def fill() -> None:
    register(_T)


_T += [
    Task(
        key="pl-ortografia", domain="polski", difficulty=1,
        title="Ortografia: uzupełnij luki (ó/u, rz/ż, ch/h)",
        prompt=(
            "Uzupełnij brakujące litery w wyrazach, podając CAŁE wyrazy w jednej linii, oddzielone przecinkami:\n"
            "1) k_ń, 2) ma_ż, 3) hała_, 4) ż_łw, 5) wie_ż"
        ),
        max_tokens=150,
        evaluator=contains_all(["koń", "mąż", "hałas", "żółw", "wieża"]),
        expect="koń, mąż, hałas, żółw, wieża",
    ),
    Task(
        key="pl-gramatyka-przypadki", domain="polski", difficulty=2,
        title="Przypadki: odmiana rzeczownika",
        prompt=(
            "Odmień rzeczownik `kot` przez przypadki (mianownik, dopełniacz, celownik, biernik, narzędnik, "
            "miejscownik, wołacz). Format: `M: ..., D: ..., C: ..., B: ..., N: ..., Ms: ..., W: ...`."
        ),
        max_tokens=250,
        evaluator=contains_all(["kot", "kota", "kotu", "kotem", "kocie"]),
        expect="kot, kota, kotu, kota, kotem, kocie, kocie",
    ),
    Task(
        key="pl-czesci-mowy", domain="polski", difficulty=2,
        title="Części mowy",
        prompt=(
            "W zdaniu: 'Szybki kot wczoraj zjadł dwa smaczne obiady.' wskaż części mowy dla wyrazów: "
            "szybki, wczoraj, dwa. Format: `szybki: ..., wczoraj: ..., dwa: ...`."
        ),
        max_tokens=250,
        evaluator=any_group([["przymiotnik"], ["przysłówek", "przyslowek"], ["liczebnik"]]),
        expect="przymiotnik, przysłówek, liczebnik",
    ),
    Task(
        key="pl-poprawnosc", domain="polski", difficulty=1,
        title="Korekta błędów językowych",
        prompt="Popraw zdanie, zachowując znaczenie: `Wczoraj poszłem do sklepu i kupiłem pięc jabłek.`\nPodaj tylko poprawione zdanie.",
        max_tokens=200,
        evaluator=any_group([["poszedłem", "poszłam", "poszliśmy"], ["pięć", "piec", "5"]]),
        expect="Wczoraj poszedłem do sklepu i kupiłem pięć jabłek.",
    ),
    Task(
        key="pl-idiom", domain="polski", difficulty=2,
        title="Znaczenie powiedzenia",
        prompt=("Wyjaśnij jednym zdaniem, co znaczy powiedzenie „rzucać grochem o ścianę”."),
        max_tokens=200,
        evaluator=any_group([["bezskuteczni", "na próżno", "bez efektu", "daremnie", "nie przynosi", "bez rezultatu", "marnować"]]),
        expect="mówić/działać bezskutecznie",
    ),
    Task(
        key="pl-idiom-2", domain="polski", difficulty=2,
        title="Dopasowanie powiedzeń do znaczeń",
        prompt=(
            "Dopasuj powiedzenia do znaczeń (każde z literą):\n"
            "1) 'Bułka z masłem'  2) 'Robić z igły widły'  3) 'Mieć muchy w nosie'\n"
            "A. wyolbrzymiać problem  B. być złym/obrażonym  C. coś bardzo łatwego\n"
            "Format: `1-LITERA, 2-LITERA, 3-LITERA`."
        ),
        max_tokens=200,
        evaluator=matches(r"1\s*[-–]\s*c\s*,?\s*2\s*[-–]\s*a\s*,?\s*3\s*[-–]\s*b"),
        expect="1-C, 2-A, 3-B",
    ),
    Task(
        key="pl-streszczenie", domain="polski", difficulty=2,
        title="Streszczenie ze ścisłym limitem",
        prompt=(
            "Streszcz poniższy tekst w maksymalnie 20 słowach. Zwróć tylko streszczenie.\n\n"
            "„Od 1 stycznia 2027 roku w Białymstoku zacznie obowiązywać strefa czystego transportu, "
            "obejmująca ścisłe centrum miasta. Wjazd do niej będą miały wyłącznie pojazdy elektryczne, "
            "wodorowe oraz te spełniające najnowsze normy emisji spalin. Mieszkańcy będą mogli do końca "
            "2027 roku wykupić tańsze abonamenty, a przedsiębiorcy dostaną dodatkowe pół roku na "
            "dostosowanie flot. Miasto planuje też rozbudowę sieci stacji ładowania oraz buspasów.”"
        ),
        max_tokens=250,
        evaluator=lambda text, _r=(""): _eval_summary(text),
        expect="Od 2027 r. w Białymstoku strefa czystego transportu ograniczy wjazd do centrum.",
    ),
    Task(
        key="pl-homonimy", domain="polski", difficulty=2,
        title="Rozróżnienie znaczeń (polisemia)",
        prompt=(
            "Wyraz `zamek` może znaczyć co najmniej trzy rzeczy. Podaj trzy różne znaczenia, "
            "każde w osobnej linii, bez powtórzeń."
        ),
        max_tokens=250,
        evaluator=any_group([["drzwi", "budowl", "fortec", "warown"], ["suwak", "kurtk", "spodni"], ["broni", "bron", "pistolet", "karabin"]]),
        expect="1) budowla obronna, 2) suwak w kurtce, 3) mechanizm w broni palnej",
    ),
    Task(
        key="pl-rejestr", domain="polski", difficulty=3,
        title="Zmiana rejestru wypowiedzi",
        prompt=(
            "Przekształć zdanie na formę oficjalną (email do klienta, forma 'Państwo'), zachowując sens:\n"
            "`Ej, nie ogarniam czemu faktura znowu nie przyszła, ogarnijcie to szybko.`"
        ),
        max_tokens=300,
        evaluator=lambda text, _r=(""): _eval_official(text),
        expect="oficjalny email, 'Państwo', bez slangu",
    ),
    Task(
        key="pl-antonimy", domain="polski", difficulty=1,
        title="Antonimy",
        prompt=(
            "Podaj antonimy słów: gorący, ciężki, wcześnie, otwierać.\n"
            "Format: cztery pary `słowo - antonim`, każda w nowej linii."
        ),
        max_tokens=200,
        evaluator=any_group([["zimny", "chłodny"], ["lekki"], ["późno", "pozno"], ["zamykać", "zamykac"]]),
        expect="zimny / lekki / późno / zamykać",
    ),
    Task(
        key="pl-skladnia", domain="polski", difficulty=3,
        title="Analiza składniowa",
        prompt=(
            "W zdaniu: 'Wczoraj wieczorem dziewczynka podarowała koleżance książkę.' wskaż podmiot, "
            "orzeczenie i dopełnienia. Format: `Podmiot: ..., Orzeczenie: ..., Dopełnienia: ...`."
        ),
        max_tokens=300,
        evaluator=contains_all(["dziewczynka", "podarowała", "koleżance", "książkę"]),
        expect="dziewczynka / podarowała / koleżance, książkę",
    ),
    Task(
        key="pl-falszywy-przyjaciel", domain="polski", difficulty=2,
        title="Pułapki tłumaczeniowe",
        prompt=(
            "Co znaczy angielskie słowo `eventually`? Odpowiedz po polsku, jednym słowem lub krótkim zwrotem. "
            "Uwaga: to nie jest 'ewentualnie'."
        ),
        max_tokens=200,
        evaluator=any_group([["ostatecznie", "w końcu", "w koncu", "finalnie", "wreszcie", "z czasem", "w końcowym"]]),
        expect="ostatecznie / w końcu",
    ),
]


def _eval_summary(text: str) -> tuple[float, str]:
    words = re.findall(r"[A-Za-zĄĆĘŁŃÓŚŹŻąćęłńóśźż0-9]+", text or "")
    n = len(words)
    body = (text or "").lower()
    has_city = "białymstok" in body or "bialymstok" in body
    has_topic = "czyst" in body and ("transport" in body or "stref" in body)
    if n > 20:
        return 0.0, f"{n} słów (limit 20)"
    if n == 0:
        return 0.0, "pusta odpowiedź"
    return (0.5 * has_city + 0.5 * has_topic), f"{n} słów, miasto={has_city}, temat={has_topic}"


def _eval_official(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    formal = any(k in body for k in ("państwo", "państwa", "uprzejmie", "proszę", "prosze", "zwracam się", "zwracam sie", "szanowni"))
    slang = [k for k in ("ogarn", "ej,", "spoko", "luz", "czemu") if k in body]
    polite_all = contains_all(["faktur"])(text)[0]
    # PUŁAPKA: samo PRZEPISANIE treści zadania zawiera „Państwo" (w nawiasie)
    # i „faktura", więc dawało 0,70 — powyżej progu. Wymagamy ŚLADU PRZEKSZTAŁCENIA:
    # zwrotu grzecznościowego, którego w treści zadania nie ma.
    #
    # („proszę" i „zwracam się" są w treści zadania — jako przykłady — więc NIE mogą
    # być dowodem; zostają tylko zwroty, których prompt nie zawiera.)
    przeksztalcenie = any(k in body for k in ("uprzejmie", "szanowni", "z poważaniem",
                                              "będę wdzięczny", "bede wdzieczny",
                                              "prosimy o", "proszę o pilne", "prosze o pilne",
                                              "z góry", "z gory"))
    # waga przekształcenia podniesiona: bez niego to nie jest wykonane zadanie,
    # a samo „Państwo" i „faktura" są w treści (0,45 + 0,10 = 0,55 < 2/3)
    # Brak slangu NIE jest osiągnięciem — „Nie wiem." go nie zawiera i dostawało 0,15
    # za nic. Waga slangu przeszła na formalność i przekształcenie. Dodatkowo bez treści
    # zadania (słowo o fakturze) nie ma czego przekształcać, więc wynik jest zerowany.
    if not polite_all:
        return 0.0, f"brak treści zadania (słowo o fakturze): {text.strip()[:60]!r}"
    score = 0.35 * formal + 0.10 * polite_all + 0.55 * przeksztalcenie
    return score, (f"oficjalny={formal}, slang={slang or 'brak'}, "
                   f"sens zachowany={polite_all > 0}, przeksztalcenie={przeksztalcenie}")
