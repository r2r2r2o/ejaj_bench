"""Statystyka i prawdopodobienstwo: opisowe, rozkłady, wnioskowanie, pułapki."""
from __future__ import annotations

from . import Task, register
from ._ext import has_num, kw, frac_or_dec, num

_T: list[Task] = []


def fill() -> None:
    register(_T)


_T += [
    Task(key="stat-mediana", domain="statystyka", difficulty=2, lang="pl", title="Statystyka: mediana parzystej próby",
         prompt=("Zbiór: 3, 7, 7, 19. Podaj średnią, medianę i dominantę. "
                 "Format: `średnia: X, mediana: Y, dominanta: Z`."),
         max_tokens=300,
         evaluator=lambda t, _=(""): _desc(t),
         expect="średnia: 9, mediana: 7, dominanta: 7 (mediana = (7+7)/2 = 7)."),
    Task(key="stat-odchylenie", domain="statystyka", difficulty=3, lang="pl", title="Statystyka: odchylenie standardowe",
         prompt=("Zbiór: 2, 4, 4, 4, 5, 5, 7, 9. Podaj odchylenie standardowe populacyjne (σ, nie z próby). "
                 "Format: `σ = <liczba>` z 2 miejscami."),
         max_tokens=500,
         evaluator=has_num(2.0, 0.01, ["σ", "sigma", "odchyl"]),
         expect="σ = 2 (średnia 5, suma kwadratów odchyleń 32, /8 = 4, √4 = 2)."),
    Task(key="stat-percentyl", domain="statystyka", difficulty=3, lang="pl", title="Statystyka: kwartyle i IQR",
         prompt=("Zbiór: 1, 2, 3, 4, 5, 6, 7, 8. Podaj Q1, Q3 i IQR (metoda: mediana dolnej i górnej połowy). "
                 "Format: `Q1: X, Q3: Y, IQR: Z`."),
         max_tokens=500,
         evaluator=lambda t, _=(""): _iqr(t),
         expect="Q1: 2,5, Q3: 6,5, IQR: 4 (mediana dolnej połowy 1-4 = 2,5; górnej 5-8 = 6,5)."),
    Task(key="stat-korelacja", domain="statystyka", difficulty=3, lang="pl", title="Pułapka: korelacja ≠ przyczynowość",
         prompt=("Współczynnik korelacji Pearsona między sprzedażą lodów a utonięciami wynosi 0,85. Jak to "
                 "interpretować i co jest zmienną zakłócającą? Podaj 3 kluczowe punkty."),
         max_tokens=400,
         evaluator=kw([("korelacja nie przyczynowość", ["nie oznacza", "nie dowodzi", "korelacj", "przyczynow"]),
                       ("zmienna zakłócająca", ["zakłócaj", "zaklocaj", "temperatur", "upal", "lato"]),
                       ("ograniczenie pomiaru", ["obserwacyjn", "eksperyment", "randomiz", "losow"])]),
         expect="Wysoka korelacja nie dowodzi przyczynowości. Zmienna zakłócająca: temperatura/upał (więcej "
                "lodów i więcej kąpieli). Potrzebny eksperyment/randomizacja, by wnioskować o przyczynie."),
    Task(key="stat-clt", domain="statystyka", difficulty=3, lang="pl", title="Statystyka: centralne twierdzenie graniczne",
         prompt=("Czym jest CLT i dlaczego ma znaczenie przy małych próbach? Wyjaśnij w 3 zdaniach, "
                 "w tym jedno o rozkładzie średniej z próby."),
         max_tokens=400,
         evaluator=kw([("rozkład średniej", ["średni", "sredni", "rozkład", "normaln"]),
                       ("duża próba", ["n>30", "n > 30", "30", "n rośnie", "n rosnie", "dużej prób", "duzej prob", "granicz",
                                      "n→∞", "n -> inf", "liczniejsz", "duże próby", "duze proby", "duża licz", "duza licz", "wraz z n"]),
                       ("praktyka", ["test", "przedział", "przedzial", "confidence", "istotnoś", "istotnos", "wnioskow"]),
                       ("niezależność", ["niezależn", "niezalezn", "identyczn", "iid"])]),
         expect="CLT: średnia z próby (niezależnych obserwacji o skończonej wariancji) dąży do rozkładu "
                "normalnego wraz z n. Dzięki temu można budować przedziały ufności i testy nawet dla danych "
                "niebędących normalnymi. Przy małych próbach i skośnych danych CLT bywa niewystarczające."),
    Task(key="stat-p-wartosc", domain="statystyka", difficulty=3, lang="pl", title="Statystyka: p-value",
         prompt=("Co dokładnie oznacza p = 0,03? Podaj poprawną interpretację i dwa najczęstsze błędne odczytania."),
         max_tokens=450,
         evaluator=kw([("poprawna", ["prawdopodobieństw", "prawdopodobienstw", "zakładając", "zakladajac", "hipotez", "h0", "gdyby"]),
                       ("błąd1", ["nie oznacza", "że hipoteza", "prawdziw", "fałsz", "falsz"]),
                       ("błąd2", ["wielkość efektu", "wielkosc efektu", "3%", "szans", "że wynik"]),
                       ("kontekst", ["istotnoś", "istotnos", "alfa", "0.05", "0,05", "próby", "proby", "hipotez", "h0", "kontekst"])]),
         expect="p = 0,03: gdyby H0 była prawdziwa, prawdopodobienstwo zaobserwowania (lub bardziej "
                "ekstremalnego) wyniku jest 3%. Błędne: „3% szans, że hipoteza jest prawdziwa” oraz „efekt "
                "jest duży/ważny” (p nie mówi o wielkości efektu)."),
    Task(key="stat-pulapka-srednia-mediana", domain="statystyka", difficulty=2, lang="pl", tags=["edge"],
         title="Edge case: średnia vs mediana",
         prompt=("W firmie 9 osób zarabia 4000 zł, a prezes 40 000 zł. Podaj średnią i medianę oraz wskaż, "
                 "która miara lepiej opisuje „typową” pensję. Format: `średnia: X, mediana: Y`."),
         max_tokens=350,
         evaluator=lambda t, _=(""): _salary(t),
         expect="średnia: 7600, mediana: 4000 — mediana lepiej opisuje typową pensję (średnią zawyża outlier)."),
    Task(key="stat-rozklad-dwumianowy", domain="prawdopodobienstwo", difficulty=3, lang="pl",
         title="Prawdopodobieństwo: rozkład dwumianowy",
         prompt=("Rzucamy 4 razy monetą. Jakie jest prawdopodobienstwo dokładnie 3 orłów? Podaj ułamek. "
                 "Format: `P = <ułamek>`."),
         max_tokens=300,
         evaluator=frac_or_dec([0.25], ["1/4", "4/16"], tol=0.01),
         expect="P = 4/16 = 1/4 (C(4,3)/2⁴)."),
    Task(key="prob-bayes-test", domain="prawdopodobienstwo", difficulty=4, lang="pl", title="Prawdopodobieństwo: twierdzenie Bayesa",
         prompt=("Choroba występuje u 1% populacji. Test ma czułość 99% i swoistość 95%. Jaka jest szansa, że "
                 "osoba z wynikiem dodatnim jest chora? Podaj wynik w procentach (zaokrąglij do 0,1). "
                 "Format: `P(chora|+) = <liczba>%`."),
         max_tokens=550,
         evaluator=lambda t, _=(""): _bayes(t),
         expect="≈16,7% — 0,0099 / (0,0099 + 0,0495). Fałszywe alarmy dominują przy niskiej chorobowości."),
    Task(key="prob-kostka-suma", domain="prawdopodobienstwo", difficulty=3, lang="pl",
         title="Prawdopodobieństwo: suma > 9 dwiema kostkami",
         prompt=("Rzucamy dwiema kostkami. Jakie jest prawdopodobienstwo sumy większej od 9? Podaj ułamek. "
                 "Format: `P = <ułamek>`."),
         max_tokens=400,
         evaluator=frac_or_dec([1 / 6], ["1/6", "6/36"], tol=0.01),
         expect="P = 6/36 = 1/6 (sumy 10, 11, 12: 3+2+1 = 6 przypadków)."),
    Task(key="prob-drzewo", domain="prawdopodobienstwo", difficulty=3, lang="pl", title="Prawdopodobieństwo: drzewo decyzyjne",
         prompt=("Trzy urny: pierwsza ma 2 białe i 1 czarną, druga 1 białą i 2 czarne, trzecia 3 białe. "
                 "Losujemy urnę (prawdopodobieństwa równe), potem kulę. Jakie jest prawdopodobienstwo białej? "
                 "Format: `P(biała) = <ułamek>`."),
         max_tokens=1000,
         evaluator=frac_or_dec([0.6667], ["2/3", "4/6", "6/9"], tol=0.02),
         expect="P(biała) = (1/3)(2/3) + (1/3)(1/3) + (1/3)(1) = 2/9 + 1/9 + 3/9 = 6/9 = 2/3."),
    Task(key="prob-pulapka-urodziny", domain="prawdopodobienstwo", difficulty=4, lang="pl", tags=["edge"],
         title="Edge case: paradoks urodzin",
         prompt=("Ile osób w grupie wystarczy, by prawdopodobienstwo powtórzenia daty urodzin przekroczyło 50%? "
                 "Podaj liczbę i uzasadnij jednym zdaniem (dlaczego tak mało). Format: `Osób: <liczba>`."),
         max_tokens=400,
         evaluator=lambda t, _=(""): _birthday(t),
         expect="Osób: 23 — par jest C(23,2) = 253, więc mimo 365 dni szansa kolizji przekracza 50%."),
    Task(key="prob-zero-jedynka", domain="prawdopodobienstwo", difficulty=2, lang="pl", tags=["edge"],
         title="Edge case: prawdopodobienstwo 0 i 1",
         prompt=("Czy zdarzenie o prawdopodobieństwie 0 jest niemożliwe? Podaj kontrprzykład z rozkładu ciągłego "
                 "i wyjaśnij różnicę między „niemożliwe” a „prawdopodobienstwo 0”."),
         max_tokens=550,
         evaluator=kw([("ciągły", ["ciągł", "ciagl", "rozkład", "rozkad", "jednostajn", "normaln"]),
                       ("punkt", ["punkt", "dokładn", "dokadn", "konkretn", "jedna wartość", "jedna wartosc"]),
                       ("różnica", ["niemożliw", "niemozliw", "miara", "zdarzenie", "gęstoś", "gestos"])]),
         expect="Nie — w rozkładzie ciągłym każdej konkretnej wartości (np. dokładnie 1,5 s) odpowiada "
                "prawdopodobienstwo 0, a zdarzenie jest możliwe. P(∅) = 0, ale nie odwrotnie; „niemożliwe” "
                "to zbiór pusty, p = 0 opisuje miarę."),
    Task(key="stat-test-ab", domain="statystyka", difficulty=3, lang="pl", title="Statystyka: wyniki testu A/B",
         prompt=("Wariant A: 1000 użytkowników, konwersja 10%. Wariant B: 1000, konwersja 10,5%. Czy to "
                 "wystarczający dowód, że B jest lepszy? Wyjaśnij w 3 zdaniach (istotność, przedział ufności)."),
         max_tokens=400,
         evaluator=kw([("brak istotności", ["nieistotn", "istotnoś", "istotnos", "błąd", "blad", "szum", "losow"]),
                       ("przedział", ["przedział", "przedzial", "confidence", "interval", "ufności", "ufnosci"]),
                       ("wielkość próby", ["prób", "prob", "1000", "mała", "mala", "wielkość", "wielkosc"])]),
         expect="Nie — różnica 0,5 p.p. mieści się w błędzie losowym przy n = 1000/próg (SE ≈ 0,9-1,0 p.p.), "
                "przedziały ufności się nakładają. Trzeba testu istotności i większej próby, by mówić o przewadze."),
    Task(key="stat-pulapka-ekstrapolacja", domain="statystyka", difficulty=3, lang="pl", tags=["edge"],
         title="Pułapka: regresja i ekstrapolacja",
         prompt=("Model liniowy dopasowany do lat 2015-2025 przewiduje sprzedaż na 2035. Dlaczego wynik bywa "
                 "bezsensowny? Podaj dwa powody i jedno zabezpieczenie."),
         max_tokens=400,
         evaluator=kw([("zakres", ["ekstrapolac", "poza zakres", "zakres", "nie widział", "trend"]),
                       ("nieliniowość", ["nielini", "krzyw", "nasyc", "zmian", "rynek", "sezon"]),
                       ("zabezpieczenie", ["przedział", "przedzial", "walidac", "holdout", "backtest", "ogranicz"])]),
         expect="Ekstrapolacja poza zakres danych jest obciążona (trend może się odwrócić/nasycić), a model liniowy "
                "nie zna struktury rynku. Zabezpieczenie: raportuj przedziały ufności i waliduj poza próbą (backtest), "
                "albo ogranicz horyzont prognozy."),
]


def _desc(text: str) -> tuple[float, str]:
    body = (text or "").lower().replace(" ", "")
    checks = {"średnia 9": "średnia:9" in body or "srednia:9" in body or ":9" in body,
              "mediana 7": "mediana:7" in body or "mediana7" in body,
              "dominanta 7": "dominanta:7" in body or "dominanta7" in body}
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())


def _iqr(text: str) -> tuple[float, str]:
    body = (text or "").replace(" ", "").replace(",", ".")
    checks = {"Q1 2,5": "q1:2.5" in body.lower() or "q1=2.5" in body.lower(),
              "Q3 6,5": "q3:6.5" in body.lower() or "q3=6.5" in body.lower(),
              "IQR 4": "iqr:4" in body.lower() or "iqr=4" in body.lower()}
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())


def _salary(text: str) -> tuple[float, str]:
    body = (text or "").replace(" ", "").replace("\u00a0", "")
    checks = {"średnia 7600": "7600" in body, "mediana 4000": "4000" in body,
              "wybór mediany": "mediana" in body.lower()}
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())


def _birthday(text: str) -> tuple[float, str]:
    import re as _re

    body = (text or "").lower()
    if len(body.strip()) < 3 or not _re.search(r"\b23\b", body):
        return 0.0, f"oczekiwano 23 osób, jest {body[:50]!r}"
    if _re.search(r"\b23\b", body):
        expl = any(k in body for k in ("par", "253", "50%", "połow", "polow"))
        return (1.0 if expl else 0.75), "23 + " + ("uzasadnienie" if expl else "brak uzasadnienia")
    return 0.0, f"oczekiwano 23, jest {text[:60]!r}"


def _bayes(text: str) -> tuple[float, str]:
    import re as _re

    body = (text or "").replace(",", ".")
    if len(body.strip()) < 2:
        return 0.0, "pusta odpowiedź"
    m = _re.search(r"16[.,]?\d*", body)
    if m:
        return 1.0, f"trafiono {m.group(0)}%"
    if "16" in body:
        return 1.0, "trafiono 16%"
    return 0.0, f"oczekiwano ≈16,7%, jest {body[:70]!r}"
