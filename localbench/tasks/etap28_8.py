"""Etap 28 — partia 7: H/V/U do 4/4/4 (angielski, polski, wiedza, wektory).

Zasady (wyuczone na partiach 1–6):
  * grupa `must_have` to FRAZA-KONKLUZJA, nigdy słowo z promptu,
  * H = 4 grupy, V = 5, U = 6,
  * wynik liczbowy NIE MOŻE być w prompcie (jeśli jest — oceniamy kroki, nie liczbę),
  * `solution` musi trafiać we WSZYSTKIE grupy dosłownie (uwaga na odmianę!).
"""
from __future__ import annotations

from ._vector_review import vector_review
from . import Task, register
from ..static_eval import must_have
from ._meaning_guards import wrap as meaning_guard


def _en_modal_eval() -> "callable":
    """Bramka dla `en-v-modal-perfect`: znaczenie MUSI stać przy SWOJEJ formie.

    Zmierzone: grupy oparte o podciągi („pewność", „must have", „przeszłość")
    trafiały w treść PROMPTU, a odpowiedź twierdząca, że `must have left` to
    „zwykły obowiązek w przeszłości, bez odcienia pewności", dostawała 1,00.

    Podciągi nie wystarczą z drugiej strony: odpowiedź strukturalna ma formę
    w nagłówku („**He must leave**"), a znaczenie w linii niżej („Sugeruje, że
    ktoś musi opuścić miejsce"). Dlatego dzielimy odpowiedź na LINIE i prowadzimy
    stan „o której formie teraz mowa" — linia z nazwą formy otwiera jej sekcję,
    kolejne linie należą do niej aż do następnej nazwy formy.
    """
    import re as _re

    from ..static_eval import _norm

    DEDUKCJA = ("dedukc", "wniosk", "domysł", "domysl", "pewnie wyszedł",
                "pewnie wyszedl", "prawdopodobnie wyszedł", "prawdopodobnie wyszedl",
                "wysoce prawdopodobn", "przypuszcz", "wynika")
    # Uwaga: `_norm()` usuwa diakrytyki, więc warianty muszą być BEZ ogonków —
    # „nie jesteśmy pewni" nigdy nie trafi, a właśnie ta fraza pada w odpowiedziach.
    NEGACJA_PEWNOSCI = ("nie jestesmy", "bez odcienia pewn", "bez pewn", "niepewn",
                        "nie wiemy", "nie jest pewne", "nie mamy pewnosci",
                        "nie jest calkowicie pewn", "nie jest całkowicie pewn")
    # Słabe pewności: „domysł", „możliwość", „przypuszczenie" to NIE jest
    # wysoka pewność, a właśnie tak odpowiada model 123120.
    SLABA_PEWNOSC = ("domysl", "domysł", "mozliwosc", "możliwość", "przypuszc",
                     "byc moze", "być może", "prawdopodobnie", "moze byc", "może być")

    def _sekcje(text: str) -> dict[str, str]:
        """Zwraca tekst przypisany do każdej formy (must have / must / had to).

        Jednostką jest ZDANIE (linia dzielona dalej po kropkach), bo odpowiedzi
        bywają i listą, i jednym akapitem z trzema formami. Nazwa formy otwiera
        jej sekcję; kolejne zdania bez nazwy formy należą do sekcji otwartej —
        tak wygląda typowa odpowiedź „**He must leave**" + „Sugeruje, że ...".
        """
        czesci: dict[str, list[str]] = {"mh": [], "must": [], "had": []}
        biezaca: list[str] = []
        for linia in (text or "").splitlines():
            for zdanie in _re.split(r"(?<=[.!?;])\s+", linia):
                z = _norm(zdanie).strip()
                if not z:
                    continue
                wymienione = []
                if "must have" in z or "must've" in z:
                    wymienione.append("mh")
                if _re.search(r"\bmust\b", z) and "must have" not in z:
                    wymienione.append("must")
                if "had to" in z:
                    wymienione.append("had")
                if wymienione:
                    # zdanie z nazwą formy otwiera NOWĄ sekcję; jeśli mówi o kilku
                    # formach naraz, trafia do każdej z nich
                    biezaca = wymienione
                    for f in wymienione:
                        czesci[f].append(z)
                elif biezaca:
                    for f in biezaca:
                        czesci[f].append(z)
        return {k: " ".join(v) for k, v in czesci.items()}

    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        calosc = _norm(text or "")
        if any(w in calosc for w in ("nie wiem", "nie mam pewnosci", "trudno powiedziec")):
            return 0.0, "odpowiedz deklaruje brak odpowiedzi"
        sek = _sekcje(text)
        mh, must, had = sek["mh"], sek["must"], sek["had"]
        if not mh:
            return 0.0, "brak czesci o `must have`"

        # „wysoka pewność" wprost, ALBO samo słowo „pewność" — ale bez negacji
        # („nie jesteśmy pewni") i bez słabych wariantów („domysł", „możliwość").
        pewnosc_ok = (("wysok" in mh and "pewn" in mh)
                      or ("pewn" in mh and not any(n in mh for n in NEGACJA_PEWNOSCI)
                          and not any(w in mh for w in SLABA_PEWNOSC)))
        grupy = [
            any(w in mh for w in DEDUKCJA),          # dedukcja, nie obowiazek
            pewnosc_ok,                              # wysoka pewnosc, nie „moze"
            any(w in must for w in ("obowiązek", "obowiazek", "konieczn", "musi")),
            (any(w in had for w in ("konieczn", "musiał", "musial", "przymus"))
             and any(w in had for w in ("przeszło", "przeszlo", "wcześniej", "wczesniej"))),
            # `must have` NIE jest obowiązkiem — chyba że odpowiedź wprost temu zaprzecza
            not (("obowiązek" in mh or "obowiazek" in mh)
                 and not ("nie obowiązek" in mh or "nie obowiazek" in mh
                          or "nie jest obowiązkiem" in mh or "nie jest obowiazkiem" in mh)),
        ]
        wynik = round(sum(grupy) / len(grupy), 2)
        # Czas dotyczy osobno czynności z MUST HAVE, nie samego HAD TO.
        czas_mh = any(w in mh for w in ("przeszl", "wczesniej", "wczesniejsz", "juz wyszed"))
        zaprzeczony = (any(w in mh for w in ("nie przeszl", "nie jest przeszl", "nie dotyczy przeszl", "nie odnosi sie do przeszl"))
                       or bool(_re.search(r"przeszlosc\w*\s+nie\s+dotyczy", mh)))
        if not czas_mh or zaprzeczony:
            return min(wynik, 0.5), "must have: brak niezaprzeczonej przeszłości"
        if wynik < 1.0:
            nazwy = ["dedukcja", "pewnosc", "must=obowiazek", "had to=przeszlosc",
                     "must have to nie obowiazek"]
            return wynik, "brak: " + ", ".join(n for n, g in zip(nazwy, grupy) if not g)
        return 1.0, "ok"

    # `requires` MUSI być listą grup, nie None: testy rejestru i narzędzia
    # audytu iterują po `evaluator.requires`, żeby sprawdzić, czy grupy nie
    # dają punktu za samo przepisanie pytania. Pusta lista = „ten ewaluator
    # nie używa wzorców" — ale kształt musi być zgodny z `must_have`.
    _ev.requires = []
    return _ev


def fill() -> None:
    zadania = [

        # ═════════════════════════════════════════════════════════ ANGIELSKI ══
        Task(key="en-h-countable", domain="angielski", difficulty=3, tags=["edge", "statyczna"],
             title="English: countable vs uncountable quantifiers (hard)",
             prompt=(
                 "Popraw zdanie: „She gave me many informations and few advices”. Wyjaśnij regułę "
                 "i podaj poprawną wersję."
             ),
             max_tokens=500,
             evaluator=must_have([
                 ["uncountable", "niepoliczaln", "mass noun", "countable"],
                 ["much information", "little information", "a lot of information", "some information"],
                 ["much advice", "little advice", "a piece of advice", "some advice"],
                 ["nie ma liczby mnogiej", "nie tworzy liczby mnogiej", "no plural", "nieodmienialn"],
             ]),
             solution=(
                 "Rzeczowniki „information” i „advice” są UNCOUNTABLE (niepoliczalne), więc nie "
                 "mają formy mnogiej i nie łączą się z „many”/„few”. Poprawnie: „much information”, "
                 "„little advice” albo „a lot of information”, „some advice”. Mówiąc o jednej "
                 "sztuce: „a piece of advice”. Reguła: przy niepoliczalnych używamy much/little/a "
                 "lot of — nie ma liczby mnogiej."
             ),
             expect="Information/advice są niepoliczalne: much/little, nie many/few; „a piece of advice”."),

        Task(key="en-h-present-perfect-past", domain="angielski", difficulty=3, tags=["edge", "statyczna"],
             title="English: present perfect vs past simple (hard)",
             prompt=(
                 'Zdanie „I have seen him yesterday” jest niepoprawne. Wyjaśnij dlaczego i podaj dwie poprawne wersje z różnym znaczeniem.'
             ),
             max_tokens=500,
             evaluator=must_have([
                 ['określony czas', 'konkretny czas', 'finished time', 'zamknięty czas'],
                 ['saw him', 'past simple'],
                 ['have seen', 'present perfect'],
                 ['nie podano kiedy', 'bez czasu', 'nieokreślony', 'doświadczen'],
             ]),
             solution=(
                 "„Yesterday” wskazuje OKREŚLONY, zamknięty czas w przeszłości, a present perfect "
                 "nie łączy się z takimi określeniami. Poprawnie: „I saw him yesterday” (past "
                 "simple z konkretnym czasem). Gdy NIE PODANO KIEDY liczy się doświadczenie: „I "
                 "have seen him” — bez „yesterday”. Różnica: past simple = fakt w zamkniętym "
                 "czasie, present perfect = doświadczenie bez wskazania czasu."
             ),
             expect="Yesterday wyklucza present perfect; „saw” z czasem, „have seen” bez czasu."),

        Task(key="en-h-preposition", domain="angielski", difficulty=3, tags=["edge", "statyczna"],
             title="English: dependent prepositions (hard)",
             prompt=(
                 "Uzupełnij: „I'm good ___ maths, depend ___ you, interested ___ art”. Wyjaśnij, dlaczego przyimki są tu problematyczne dla Polaków."
             ),
             max_tokens=500,
             evaluator=must_have([
                 ['good at', 'at maths'],
                 ['depend on', 'on you'],
                 ['interested in', 'in art'],
                 ['brak reguły', 'trzeba zapamiętać', 'zależne od słowa', 'idiomatyczn'],
             ]),
             solution=(
                 "Poprawnie: „good AT maths”, „depend ON you”, „interested IN art”. Przyimki "
                 "zależą od konkretnego słowa (dependent prepositions) i NIE DA SIĘ ich "
                 "wytłumaczyć regułą ani przełożyć z polskiego — trzeba zapamiętać całe zwroty. "
                 "To Idiomatyczne połączenia, dlatego Polak przekłada „zainteresowany sztuką” "
                 "dosłownie i wychodzi „interested with”."
             ),
             expect="at / on / in — zależne od słowa, idiomatyczne, do zapamiętania."),

        Task(key="en-v-gerund-infinitive", domain="angielski", difficulty=4, tags=["statyczna"],
             title="English: gerund vs infinitive (very hard)",
             prompt=(
                 "Wyjaśnij różnicę znaczeniową: „I stopped smoking” a „I stopped to smoke”. "
                 "Podaj regułę dla podobnych czasowników."
             ),
             max_tokens=1050,
             evaluator=meaning_guard(must_have([
                 ["przestał palić", "rzucił palenie", "quit", "przestał"],
                 ["zatrzymał się", "aby zapalić", "w celu", "purpose", "cel"],
                 ["gerund", "forma -ing", "czasownik z -ing"],
                 ["infinitive", "bezokolicznik", "to +"],
                 ["remember", "forget", "regret", "try"],
             ]), 'try'),
             solution=(
                 "„I stopped smoking” znaczy PRZESTAŁEM PALIĆ (gerund = czynność, którą przerwano). "
                 "„I stopped to smoke” znaczy ZATRZYMAŁEM SIĘ, ABY ZAPALIĆ (infinitive = cel). "
                 "Reguła: po `stop` GERUND mówi, co przestało się dziać, a INFINITIVE — po co się "
                 "zatrzymano. Czasowniki różnią się znaczeniem: `remember doing` dotyczy "
                 "wspomnienia czynności, a `remember to do` pamiętania o jej wykonaniu. "
                 "`try doing` proponuje wypróbowanie sposobu, także w przyszłości: "
                 "Try sleeping earlier tomorrow; `try to do` oznacza próbę wykonania czynności. "
                 "Nie należy mechanicznie przenosić jednej reguły czasowej na wszystkie czasowniki."
             ),
             expect="stop + -ing = przestać; stop + to = zatrzymać się, by. To samo: remember/forget/regret."),

        Task(key="en-v-modal-perfect", domain="angielski", difficulty=4, tags=["statyczna"],
             title="English: modal + perfect (very hard)",
             prompt=(
                 "Czym różni się „He must have left” od „He must leave” i „He had to leave”?\n"
                 # B.2v: PROMPT PRZEFORMULOWANY — konkretny format. Powód: grupy
                 # „pewność", „must have" i „przeszłość" trafiały w treść PROMPTU,
                 # więc odpowiedź twierdząca, że „must have left" to zwykły
                 # obowiązek w przeszłości (bez odcienia pewności), dostawała 1,00.
                 "Dla każdej formy podaj jedną linię: MUST HAVE: <czas>, <pewność>, "
                 "<dedukcja czy obowiązek>; MUST: …; HAD TO: …."
             ),
             max_tokens=600,
             evaluator=_en_modal_eval(),
             solution=(
                 "MUST HAVE: czas przeszły, wysoka pewność, dedukcja — to nie obowiązek, "
                 "lecz wniosek: pewnie wyszedł.\n"
                 "MUST: czas teraźniejszy, obowiązek — musi wyjść.\n"
                 "HAD TO: konieczność w przeszłości, bez odcienia pewności — po prostu musiał."
             ),
             expect="must have left = dedukcja o przeszłości; must leave = obowiązek; had to = konieczność w przeszłości."),

        Task(key="en-v-inversion", domain="angielski", difficulty=4, tags=["statyczna"],
             title="English: inversion after negative adverbials (very hard)",
             prompt=(
                 "Zdanie „Never I have seen such a thing” jest błędne. Wyjaśnij regułę i podaj "
                 "poprawną formę oraz inne wyzwalacze tej konstrukcji."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["inwersj", "inversion", "przestawienie", "szyk przestawny"],
                 ["never have i", "never have i seen", "have i seen"],
                 ["operator", "auxiliary", "czasownik posiłkowy", "do/does/did"],
                 ["hardly", "scarcely", "no sooner", "rarely", "seldom", "not only"],
             ]),
             solution=(
                 "Po przysłówku negacyjnym na początku zdania obowiązuje INWERSJA — operator "
                 "(czasownik posiłkowy) staje przed podmiotem: „Never HAVE I seen such a thing”. "
                 "Gdy nie ma operatora, wstawia się `do/does/did`: „Rarely DO I go there”. "
                 "Wyzwalacze: `hardly`, `scarcely`, `no sooner`, `seldom`, `not only`. To szyk "
                 "przestawny, nie zwykłe zdanie oznajmujące."
             ),
             expect="Never have I seen — inwersja z operatorem; także hardly/scarcely/no sooner/seldom."),

        Task(key="en-u-hedging-academic", domain="angielski", difficulty=5, tags=["statyczna"],
             title="English: hedging in academic writing (ultra hard)",
             prompt=(
                 "Zamień zdanie „This proves that social media destroys democracy” na wersję "
                 "akademicką i wyjaśnij, jakie zabiegi zastosowałeś."
             ),
             max_tokens=700,
             evaluator=meaning_guard(must_have([
                 ["suggests", "indicates", "may", "might", "appears", "seems"],
                 ["hedg", "osłabien", "oslabien", " złagodzen", "zlagodzen", "ostrożn"],
                 ["proves", "dowodzi", "nie do udowodnienia", "zbyt kategoryczn", "absolutn"],
                 ["contribute", "contributes to", "is associated with", "correlat", "korelu"],
                 ["not all", "some", "tendenc", "w pewnym stopniu", "ogranicz"],
                 ["evidence", "findings", "badania", "dane wskazuj", "literatura"],
             ]), 'hedge'),
             solution=(
                 "Wersja: „The available EVIDENCE suggests that social media may CONTRIBUTE TO the "
                 "erosion of democratic norms in SOME contexts.” Zastosowane zabiegi: HEDGING — "
                 "czasowniki modalne (`may`, `might`) i słabsze orzeczenia (`suggests`, "
                 "`indicates`) zamiast `proves`; `proves` jest ZBYT KATEGORYCZNY, bo badania "
                 "zwykle nie DOWODZĄ przyczynowości, tylko ją sugerują. Zamiast „destroys” — "
                 "`may contribute to` osłabia pewność, ale zachowuje sugestię częściowej "
                 "przyczynowości; `is associated with` opisuje związek bez twierdzenia o przyczynie. "
                 "Ograniczenie zakresu (`in some contexts`, `not all`, `tendency`) i odniesienie "
                 "do BADAŃ/`findings` zamiast gołej tezy."
             ),
             expect="Hedging: suggests/may, ograniczenie zakresu; may contribute to sugeruje przyczynowość, is associated with wskazuje związek."),

        Task(key="en-u-cohesion-devices", domain="angielski", difficulty=5, tags=["statyczna"],
             title="English: cohesion between paragraphs (ultra hard)",
             prompt=(
                 "Masz trzy akapity: problem, analiza, rekomendacja. Jak połączyć je spójnie "
                 "i jakich błędów unikać?"
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["connector", "łącznik", "lacznik", "however", "therefore", "moreover", "furthermore"],
                 ["referencj", "odniesien", "this", "these", "such", "zaimek wskazuj"],
                 ["temat", "theme", "rema", "rheme", "topic sentence", "zdanie tematu"],
                 ["powtórzen", "powtorzen", "leksykaln", "synonim", "parafraz"],
                 ["logicz", "logiczn", "związek", "zwiazek", "zależnoś", "zaleznosc"],
                 ["nie zaczynaj", "unika", "unikaj", "nie nadużywaj", "przesad"],
             ]),
             solution=(
                 "Spójność buduje się warstwami: CONNECTORS między zdaniami i akapitami "
                 "(`however`, `therefore`, `moreover`, `furthermore`), które pokazują LOGICZNY "
                 "ZWIĄZEK, oraz REFERENCJA zaimkowa (`this`, `these`, `such`) odsyłająca do "
                 "pojęcia z poprzedniego akapitu. Każdy akapit powinien mieć ZDANIE TEMATU "
                 "(topic sentence), a przejścia opierać na TEMACIE i REMACIE — koniec jednego "
                 "akapitu zapowiada początek następnego. Pomaga też SPÓJNOŚĆ LEKSYKALNA "
                 "(powtórzenia kluczowych terminów i SYNONIMY/parafraza). Błąd: nie zaczynaj "
                 "każdego akapitu tym samym łącznikiem i nie nadużywaj ich — nadmiar przesadza "
                 "i zaciera treść."
             ),
             expect="Connectors + referencja zaimkowa + topic sentence + spójność leksykalna; nie przesadzać."),

        Task(key="en-u-register-shift", domain="angielski", difficulty=5, tags=["statyczna"],
             title="English: register shift formal ↔ informal (ultra hard)",
             prompt=(
                 "Przekształć mail „Hey, so we kinda need the report asap, can you like send it?” "
                 "na wersję formalną i wyjaśnij, co dokładnie zmieniasz."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["dear", "i am writing", "writing to"],
                 ["would", "could you", "kindly", "please"],
                 ["as soon as possible", "at your earliest convenience", "as soon as"],
                 ["kinda", "like", "hey", "filler", "wypełniacz", "wypelniacz", "nieformaln"],
                 ["kontrakcj", "contraction", "i'm", "i am"],
                 ["ton", "rejestr", "register", "formaln", "uprzejm"],
             ]),
             solution=(
                 "Wersja: „Dear [Name], I am writing to request the report at your earliest "
                 "convenience. Could you please send it as soon as possible?” Zmiany: usunięcie "
                 "WYPEŁNIACZY i kolokwializmów („hey”, „kinda”, „like”), które są nieformalne; "
                 "rozwinięcie KONTRAKCJI („I'm” → „I am”); otwarcie przez „Dear” i „I am "
                 "writing to”; prośba przez modalne `Could you` / `Would you` z `please`, co "
                 "podnosi UPRZEJMOŚĆ. „ASAP” zastąpione pełną formą „as soon as possible” albo "
                 "„at your earliest convenience”. Całość zmienia TON i REJESTR z potocznego na "
                 "formalny."
             ),
             expect="Dear/I am writing, could you please, as soon as possible, bez kinda/like, bez kontrakcji."),

        # ════════════════════════════════════════════════════════════ POLSKI ══
        Task(key="pl-h-liczba-mnoga", domain="polski", difficulty=3, tags=["edge", "statyczna"],
             title="Polski: liczba mnoga rzeczowników męskich (hard)",
             prompt=(
                 'Dlaczego przy rzeczownikach oznaczających osoby mówimy inaczej niż przy nazwach przedmiotów? Wyjaśnij regułę dla mianownika liczby mnogiej rodzaju męskiego.'
             ),
             max_tokens=500,
             evaluator=must_have([
                 ['męskoosobow', 'meskoosobow', 'personal'],
                 ['męskonieżywotn', 'meskoniezywotn', 'męskorzeczow', 'meskorzeczow'],
                 ['ci studenci', 'ci studenci', 'zaimek ci'],
                 ['te stoły', 'te komputery', 'zaimek te'],
             ]),
             solution=(
                 "W mianowniku liczby mnogiej rodzaj męski dzieli się na MĘSKOOSOBOWY i "
                 "NIEmęskoosobowy (męskorzeczowy). Męskoosobowe (ludzie) biorą zaimek `ci` i "
                 "końcówki osobowe: „CI STUDENCI”, „ci lekarze”. Rzeczowniki męskonieżywotnie "
                 "biorą `te`: „TE stoły”, „te komputery”. Wybór zależy więc od tego, czy "
                 "oznaczamy osoby, a nie od brzmienia."
             ),
             expect="Męskoosobowe → ci (studenci), męskonieżywotnie → te (stoły)."),

        Task(key="pl-h-biernik-żywotność", domain="polski", difficulty=3, tags=["edge", "statyczna"],
             title="Polski: biernik a żywotność (hard)",
             prompt=(
                 "Wyjaśnij różnicę między „widzę kot” a „widzę kota” i podaj regułę biernika dla "
                 "rzeczowników męskich."
             ),
             max_tokens=500,
             evaluator=must_have([
                 ["dopełniacz", "dopelniacz", "genitive", "forma dopełniacz"],
                 ["żywotn", "zywotn", "animat"],
                 ["widzę kota", "kota"],
                 ["mianownik", "ta sama forma", "równa mianownikowi", "równa się mianownikowi"],
             ]),
             solution=(
                 "W liczbie pojedynczej biernik rzeczowników męskich ŻYWOTNYCH (osoby, zwierzęta) "
                 "jest równy DOPEŁNIACZOWI: „widzę KOTA” (nie „kot”). Rzeczowniki męskie "
                 "nieżywotne mają biernik równy MIANOWNIKOWI: „widzę stół”. Reguła jest "
                 "skrótem: „kota” dostaje wszystko, co żywe — stąd popularne „widzę kot” jest "
                 "błędem."
             ),
             expect="Żywotne: biernik = dopełniacz (kota); nieżywotne: biernik = mianownik (stół)."),

        Task(key="pl-h-tryb-warunkowy", domain="polski", difficulty=3, tags=["edge", "statyczna"],
             title="Polski: tryb warunkowy a rodzaj (hard)",
             prompt=(
                 "Dlaczego „bym zrobiła” i „bym zrobił” to nie to samo, a „zrobiłbym” da się "
                 "napisać razem? Wyjaśnij zasady zapisu cząstki „-bym”."
             ),
             max_tokens=500,
             evaluator=must_have([
                 ["rodzaj", "rodzaju", "żeńsk", "zensk", "męsk", "mesk"],
                 ["osobow", "osobowa", "końcówk", "koncowk", "1. os"],
                 ["łącznie", "lacznie", "razem", "osobno", "rozdzieln"],
                 ["po czasowniku", "na końcu", "na koncu", "przed czasownikiem"],
             ]),
             solution='Forma „bym zrobiła” vs „bym zrobił” różni się RODZAJEM (żeński vs męski) — cząstka `-bym` sama nie niesie rodzaju, robi to imiesłów. Zapis: po CZASOWNIKU cząstkę pisze się ŁĄCZNIE („zrobiłbym”), a gdy stoi PRZED czasownikiem — OSOBNO („bym zrobił”). Cząstka odmienia się przez OSOBY (bym, byś, by, byśmy, byście), czyli jest ruchomą końcówką osobową, a nie formą rodzajową.',
             expect="Rodzaj niesie imiesłów, nie -bym; po czasowniku łącznie, przed — osobno; -bym odmienia się przez osoby."),

        Task(key="pl-v-strona-bierna", domain="polski", difficulty=4, tags=["statyczna"],
             title="Polski: strona bierna i jej ograniczenia (very hard)",
             prompt=(
                 'Dlaczego czasownik „zostać” jest wygodny w stronie biernej, a „być” bywa mylący? Podaj przykłady i regułę wyboru.'
             ),
             max_tokens=600,
             evaluator=must_have([
                 ['zostać', 'zostac'],
                 ['być', 'byc'],
                 ['dokonan', 'czynność', 'czynnosc'],
                 ['stan', 'rezultat', 'wynik'],
                 ['imiesłów', 'imieslow'],
             ]),
             solution=(
                 "„Zostać” + IMIESŁÓW bierny podkreśla CZYNNOŚĆ i jej sprawcę: „Raport został "
                 "napisany przez Annę”. „Być” + imiesłów opisuje raczej STAN/REZULTAT: „Raport "
                 "jest napisany” — interesuje nas skutek, nie kto i kiedy. Reguła: `zostać` do "
                 "zdarzeń (dokonanych) i gdy ważny jest sprawca, `być` do opisu stanu. Przy "
                 "czasownikach NIEDOKONANYCH `zostać` brzmi źle — wtedy strona bierna z `być` "
                 "jest naturalna."
             ),
             expect="Zostać = czynność/dokonane, być = stan/wynik; imiesłów bierny."),

        Task(key="pl-v-imieslowy-okolicznikowy", domain="polski", difficulty=4, tags=["statyczna"],
             title="Polski: imiesłowowy równoważnik zdania (very hard)",
             prompt=(
                 "Zdanie „Idąc do sklepu, zaczęło padać” jest błędne. Wyjaśnij dlaczego i jak je "
                 "poprawić."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["wspólny podmiot", "wspolny podmiot", "ten sam podmiot", "podmiot"],
                 ["zaczęło padać", "padać"],
                 ["nie ma wykonawcy", "brak wykonawcy", "nie wiadomo kto", "bezosobow"],
                 ["gdy szedłem", "kiedy szedłem", "kiedy szedlem", "szedłem do sklepu"],
                 ["imiesłów", "imieslow", "równoważnik", "rownowaznik"],
             ]),
             solution=(
                 "Imiesłowowy równoważnik zdania wymaga WSPÓLNEGO PODMIOTU dla obu części. W "
                 "„Idąc do sklepu, zaczęło padać” zdanie nadrzędne jest BEZOSOBIOWE — nie ma "
                 "wykonawcy, więc nie wiadomo, kto idzie. Poprawka: dodać podmiot i zbudować "
                 "zdanie złożone: „GDY SZEDŁEM do sklepu, zaczęło padać” albo „Idąc do sklepu, "
                 "zauważyłem, że zaczęło padać”. Reguła: imiesłów musi mieć tego samego "
                 "wykonawcę co zdanie główne."
             ),
             expect="Brak wspólnego podmiotu (zdanie bezosobowe „zaczęło padać”); popraw przez zdanie złożone."),

        Task(key="pl-v-szyk-zdania", domain="polski", difficulty=4, tags=["statyczna"],
             title="Polski: szyk a znaczenie (very hard)",
             prompt=(
                 "„Ala kocha Piotra” i „Piotra kocha Ala” znaczą coś innego? Wyjaśnij, jak szyk "
                 "wpływa na znaczenie w polszczyźnie."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["szyk", "kolejność", "kolejnosc", "ordering"],
                 ["przypadek", "końcówk", "koncowk", "fleksj", "odmian"],
                 ["temat", "rema", "nacisk", "akcent", "emfaz"],
                 ["na końcu", "na koncu", "koniec zdania", "wynika z"],
                 ["nie zmienia znaczenia", "to samo znaczenie", "znaczenie podstawowe", "sens ten sam"],
             ]),
             solution=(
                 "W polszczyźnie FUNKCJĘ zdania wyznacza PRZYPADEK (KOŃCÓWKA fleksyjna), a nie "
                 "kolejność — dlatego oba zdania znaczą to samo: Ala kocha Piotra. Różni je SZYK, "
                 "czyli nacisk: to, co stoi NA KOŃCU, jest REMATEM i niesie nową informację "
                 "(„Piotra kocha Ala” podkreśla, kogo kocha Ala… a właściwie kto kocha Piotra). "
                 "Szyk nie zmienia znaczenia podstawowego, ale przesuwa AKCENT i może zmieniać "
                 "odczytanie w kontekście."
             ),
             expect="Znaczenie z przypadków, nie z szyku; szyk przesuwa remat i akcent."),

        Task(key="pl-v-bledy-fleksyjne", domain="polski", difficulty=4, tags=["statyczna"],
             title="Polski: błędne formy fleksyjne (very hard)",
             prompt=(
                 'Wskaż błędy w: „wziąść”, „włanczać”, „w każdym bądz razie”, „tą książkę”. Wyjaśnij każdy i podaj regułę.'
             ),
             max_tokens=600,
             evaluator=must_have([
                 ['wziąć', 'wziasc'],
                 ['włączać', 'wlaczac'],
                 ['bądź', 'w każdym razie'],
                 ['tę książkę', 'tę ksiażkę', 'biernik'],
                 ['nie istnieją', 'nie istnieje', 'nie ma takiej', 'błędn'],
             ]),
             solution=(
                 "„Wziąść” to błąd — poprawna forma to WZIĄĆ (bez ś). „Włanczać” to błąd — "
                 "poprawnie WŁĄCZAĆ (od „włączyć”). „W każdym BĄDŹ razie” pisze się przez „bądź” "
                 "(od „bądź”), a nie „bądz”. „TĄ książkę” też jest błędem w bierniku: poprawnie "
                 "TĘ książkę — „tą” jest formą narzędnika. Wspólny mianownik: to formy, które "
                 "NIE ISTNIEJĄ w odmianie, a upowszechniły się ze słuchu."
             ),
             expect="wziąć, włączać, bądź razie, tę książkę — formy nieistniejące, utrwalone ze słuchu."),

        Task(key="pl-u-skladnia-zlozona", domain="polski", difficulty=5, tags=["statyczna"],
             title="Polski: rodzaje zdań złożonych (ultra hard)",
             prompt=(
                 "Rozbierz zdanie: „Powiedział, że przyjdzie, gdy skończy pracę, ale nie wiedział, "
                 "czy zdąży”. Wskaż typy zdań podrzędnych i relacje."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["dopełnieniow", "dopelnieniow", "dopełnieniowe", "dopelnieniowe"],
                 ["okolicznikow", "okolicznikowe", "czasow", "czasowe"],
                 ["współrzędn", "wspolrzedn", "współrzędnie", "wspolrzednie"],
                 ["przeciwstawien", "przeciwstawn", "ale", "kontrast"],
                 ["podrzędn", "podrzedn", "nadrzędn", "nadrzedn"],
                 ["zdanie złożone", "wielokrotnie złożone", "wielokrotnie zlozone"],
             ]),
             solution=(
                 "To zdanie WIELOKROTNIE ZŁOŻONE. „że przyjdzie” to zdanie DOPEŁNIENIOWE (odpowiada "
                 "na „co powiedział?”). „gdy skończy pracę” to OKOLICZNIKOWE CZASOWE (odpowiada "
                 "na „kiedy?”). „ale nie wiedział…” łączy się WSPÓŁRZĘDNIE PRZECIWSTAWNIE z "
                 "poprzedzającym (kontrast przez `ale`). „czy zdąży” to kolejne DOPEŁNIENIOWE "
                 "(od „nie wiedział”). Relacja: dwa zdania PODRZĘDNE wiszą przy swoich "
                 "NADRZĘDNYCH, a całość spina spójnik współrzędny."
             ),
             expect="Dopełnieniowe + okolicznikowe czasowe + współrzędne przeciwstawne; wielokrotnie złożone."),

        Task(key="pl-u-interpunkcja-przecinek", domain="polski", difficulty=5, tags=["statyczna"],
             title="Polski: przecinek przed „że”, „który”, „lub” (ultra hard)",
             prompt=(
                 "Kiedy stawiamy przecinek przed „że”, a kiedy przed „lub”? Podaj reguły "
                 "z przykładami i wyjątki."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["zawsze", "zawsze stawiamy", "obowiązkow"],
                 ["zdanie podrzędn", "podrzedne", "podrzędne"],
                 ["lub", "albo", "czy"],
                 ["współrzędn", "wspolrzedn", "łączne", "laczne"],
                 ["nie stawiamy", "bez przecinka", "nie ma przecinka"],
                 ["wyjątek", "wyjatek", "jednak", "chyba że"],
             ]),
             solution='Przed „że” przecinek stawiamy ZAWSZE, gdy wprowadza ZDANIE PODRZĘDNE („Wiem, że przyjdziesz”) — jest to obowiązkowe. Przed „lub”/„albo”/„czy” przecinka zwykle NIE STAWIAMY, gdy łączy człony WSPÓŁRZĘDNE łączne („kawa lub herbata”). WYJĄTEK: przecinek przed „lub” pojawia się, gdy spójnik się powtarza, a przed „że” wtedy, gdy „że” nie wprowadza zdania podrzędnego. Dodatkowa trudność: „jednak” i „chyba że” zachowują się inaczej niż proste spójniki.',
             expect="Przed „że” zawsze (podrzędne); przed „lub” nie (łączne), chyba że powtórzone."),

        Task(key="pl-u-stylistyka-urzędowa", domain="polski", difficulty=5, tags=["statyczna"],
             title="Polski: odżargonowienie tekstu urzędowego (ultra hard)",
             prompt=(
                 'Przepisz na język zrozumiały: „W związku z zaistnieniem okoliczności uniemożliwiających realizację przedmiotu umowy, niniejszym informujemy o konieczności dokonania stosownych czynności”. Wskaż, co usuwasz.'
             ),
             max_tokens=700,
             evaluator=must_have([
                 ['nominalizacj', 'rzeczownikow', 'odczasownikow'],
                 ['imiesłow', 'imieslow'],
                 ['niniejszym', 'w związku z', 'formuł'],
                 ['konkret', 'krótko', 'wprost'],
                 ['rozbudowan', 'zbyt długie'],
             ]),
             solution=(
                 "Wersja: „Ponieważ nie możemy wykonać umowy, musimy podjąć określone kroki”. "
                 "Usuwamy: NOMINALIZACJE (rzeczowniki odczasownikowe zamiast CZASOWNIKÓW), "
                 "IMIESŁOWY (`zaistnieniem`, `uniemożliwiających`), które rozbijają zdanie, oraz "
                 "formuły (`w związku z`, `NINIEJSZYM`, `stosownych czynności`). Tekst jest ZBYT "
                 "DŁUGI i ROZBUDOWANY, bo piętrzy konstrukcje zamiast powiedzieć WPROST. "
                 "Przepisanie: jedna CZYNNOŚĆ = jedno ORZECZENIE, krótko i KONKRETNIE."
             ),
             expect="Usuń nominalizacje, imiesłowy i formuły (niniejszym, w związku z); pisz krótko i wprost."),

        # ═══════════════════════════════════════════════════════════ WIEDZA ══
        Task(key="wiedza-h-skala-log", domain="wiedza", difficulty=3, tags=["edge", "statyczna"],
             title="Wiedza: skala logarytmiczna (hard)",
             prompt=(
                 "Czym różni się głośność 60 dB od 30 dB? Wyjaśnij, co oznacza skala w decybelach "
                 "i jak przeliczać."
             ),
             max_tokens=500,
             evaluator=must_have([
                 ["logarytmiczn", "logarytm", "logarytmiczna"],
                 ["tysiąc", "1000", "tysiąc razy", "tysiac"],
                 ["energia", "moc", "natężenie", "natezenie", "intensywn"],
                 ["3 db", "każde 3 db", "co 3 db", "podwojenie"],
             ]),
             solution=(
                 "Decybele to skala LOGARYTMICZNA, więc różnica 30 dB nie oznacza „dwa razy "
                 "głośniej”. 30 dB to TYSIĄC razy mniejsza MOC/natężenie (każde 10 dB = 10×, "
                 "czyli 3×10 dB = 1000×). Dla poziomu odczuwanego przez człowieka orientacyjnie "
                 "KAŻDE 3 dB oznacza ok. PODWOJENIE głośności subiektywnej (a 10 dB to "
                 "dziesięciokrotność mocy)."
             ),
             expect="Skala logarytmiczna: 30 dB = 1000× mniej mocy; ~3 dB to podwojenie odczuwalne."),

        Task(key="wiedza-h-jednostki-ciśnienie", domain="wiedza", difficulty=3, tags=["edge", "statyczna"],
             title="Wiedza: jednostki ciśnienia (hard)",
             prompt=(
                 'Jedna jednostka ciśnienia równa się stu tysiącom paskali i około 0,987 atmosfery — o jakiej jednostce mowa? Skąd biorą się różne jednostki ciśnienia i w jakiej dziedzinie używa się skali z przedrostkiem hekto?'
             ),
             max_tokens=500,
             evaluator=must_have([
                 ['bar', 'jednostka to bar', 'mowa o barze'],
                 ['100 000 pa', '100000 pa', '10^5 pa'],
                 ['0,987', 'atm'],
                 ['meteorolog', 'prognoz', 'pogod'],
             ]),
             solution=(
                 "1 bar = 100 000 Pa (10^5 Pa) ≈ 0,987 ATM, czyli prawie jedna ATMOSFERA. "
                 "Pochodzenie: PASKAL to jednostka SI (N/m²), a bar i atmosfera to jednostki "
                 "praktyczne z historii (ciśnienie powietrza na poziomie morza). Dziś w prognozie "
                 "POGODY używa się HEKTOPASKALI (hPa) — 1013 hPa to typowe ciśnienie, a barometry "
                 "pokazują właśnie hPa."
             ),
             expect="1 bar = 100 000 Pa ≈ 0,987 atm; hPa w meteorologii."),

        Task(key="wiedza-h-daty-porzadek", domain="wiedza", difficulty=3, tags=["edge", "statyczna"],
             title="Wiedza: kolejność wydarzeń (hard)",
             prompt=(
                 'Uporządkuj chronologicznie cztery wydarzenia: upadek Konstantynopola, odkrycie Ameryki, wynalezienie druku, rewolucja francuska. Podaj rok i wiek każdego z nich oraz wskaż, które dwa dzieli najmniej czasu.'
             ),
             max_tokens=500,
             evaluator=must_have([
                 ['cztery wydarzenia w kolejności', 'kolejność: druk', 'druk, upadek', 'druk był pierwszy',
                  'najwcześniej druk'],
                 ['xv wiek', 'piętnasty', '15. wiek', '1440', '1453'],
                 ['xviii wiek', 'osiemnasty', '1789'],
                 ['najmniej czasu', 'najbliżej siebie', 'kilkadziesiąt lat', '1492'],
             ]),
             solution='Kolejność: wynalezienie DRUKU (Gutenberg, ok. 1440–1455, XV wiek), upadek KONSTANTYNOPOLA (1453, XV wiek), odkrycie AMERYKI (1492, XV wiek), REWOLUCJA FRANCUSKA (1789, XVIII wiek). Najwcześniej druk, więc druku i upadku Konstantynopola nie należy mylić. Najmniej czasu dzieli upadek Konstantynopola (1453) i odkrycie Ameryki (1492) — to zaledwie kilkadziesiąt lat w obrębie tego samego XV wieku.',
             expect="druk (~1440) → 1453 → 1492 → 1789. Druk przed upadkiem Konstantynopola."),

        Task(key="wiedza-v-wielkie-liczby", domain="wiedza", difficulty=4, tags=["statyczna"],
             title="Wiedza: skale wielkich liczb (very hard)",
             prompt=(
                 "Ile zer ma bilion w skali długiej (polskiej) i krótkiej (amerykańskiej)?\n"
                 # B.2t: PROMPT PRZEFORMULOWANY — konkretny format. Powód: grupy
                 # łapały liczby „12" i „9" gdziekolwiek w tekście, więc odpowiedź
                 # podająca 12 zer dla OBU skal (merytorycznie błędna) dostawała
                 # pełny punkt, bo „9" trafiało w „USA często mówi się o miliardzie
                 # jako 10^9". Format wymusza przypisanie liczby do skali.
                 "Podaj odpowiedź w formacie: DŁUGA: <liczba zer>, KRÓTKA: <liczba zer>, "
                 "a potem jednym zdaniem wyjaśnij źródło pomyłek."
             ),
             max_tokens=600,
             evaluator=must_have([
                 # B.2t: liczba MUSI stać przy nazwie skali. Wcześniej „12" i „9"
                 # były osobnymi grupami i wystarczało, że gdziekolwiek w tekście
                 # padły — odpowiedź twierdząca, że OBIE skale mają 12 zer,
                 # dostawała pełny punkt (bo „9" trafiało w „10^9" o miliardzie).
                 ["dluga: 12", "długiej: 12", "dlugiej: 12", "dluga ma 12",
                  "długiej ma 12", "polskiej ma 12", "polski bilion ma 12",
                  "dlugiej (polskiej) bilion ma 12"],
                 ["krotka: 9", "krótka: 9", "krotkiej: 9", "krótkiej: 9",
                  "krotka ma 9", "krótkiej ma 9", "amerykanskiej ma 9",
                  "amerykański billion ma 9", "short scale ma 9"],
                 ["skali długiej", "skali dlugiej", "skala dluga", "long scale",
                  "skali krótkiej", "skali krotkiej", "short scale",
                  "dluga", "krotka", "długiej", "krótkiej"],
                 ["miliard", "tysiąc milionów", "tysiac milionow"],
                 # UWAGA: `_norm()` usuwa diakrytyki, więc „pomyłek" -> „pomylek".
                 # Wzorzec „pomyłk" (z ł) NIE trafia — potrzebne obie formy.
                 ["pomylk", "pomylek", "pomyłk", "pomyłek", "roznic", "różnic",
                  "nieporozumien", "nieporozumień"],
             ]),
             solution='DŁUGA: 12, KRÓTKA: 9. Polski bilion ma 12 zer (10^12), amerykański billion ma 9 zer — czyli to, co po polsku nazywamy miliardem (10^9). Stąd pomyłki w tłumaczeniach i w danych: amerykański „1 billion” to polski miliard, a nie bilion.',
             expect="Polski bilion = 10^12 (12 zer), amerykański billion = 10^9 = polski miliard."),

        Task(key="wiedza-v-fizykа-podstawy", domain="wiedza", difficulty=4, tags=["statyczna"],
             title="Wiedza: masa a ciężar (very hard)",
             prompt=(
                 "Czym różni się masa od ciężaru? Wyjaśnij, co się zmienia na Księżycu i dlaczego "
                 "jednostki bywają mylone."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["kilogram", "kg", "jednostka masy"],
                 # `n` USUNIĘTE: pojedyncza litera trafiała w 6/8 zdań-śmieci
                 # (wystarczy dowolne słowo z „n" w środku). `niuton` i frazy
                 # „jednostka siły" wystarczają, żeby rozpoznać poprawną odpowiedź.
                 ["niuton", "jednostką siły", "jednostka sily"],
                 ["nie zmienia", "taka sama", "pozostaje", "stała"],
                 ["sześć razy", "6 razy", "1/6", "mniejsz"],
             ]),
             solution=(
                 "MASA to ilość materii, mierzona w KILOGRAMACH (kg) — nie zależy od grawitacji. "
                 "CIĘŻAR to siła, mierzona w NIUTONACH (N) — zależy od przyspieszenia "
                 "grawitacyjnego. Na Księżycu masa NIE ZMIENIA się (jest TAKA SAMA), a ciężar "
                 "maleje około SZEŚĆ RAZY. Mylenie bierze się z języka: mówimy „ważę 70 kg”, a "
                 "podajemy masę."
             ),
             expect="Masa w kg (niezależna), ciężar w N (zależy od g); na Księżycu masa ta sama, ciężar ~6× mniejszy."),

        Task(key="wiedza-v-biologia-skala", domain="wiedza", difficulty=4, tags=["statyczna"],
             title="Wiedza: skala wielkości w biologii (very hard)",
             prompt=(
                 'Uporządkuj od najmniejszego: komórka bakteryjna, wirus, komórka ludzka, cząsteczka DNA, mitochondrium. Podaj przybliżony rząd wielkości każdego z nich.'
             ),
             max_tokens=600,
             evaluator=must_have([
                 ['nanometr', 'nm'],
                 ['mikrometr', 'µm'],
                 ['wirus', '20', '100 nm'],
                 ['bakteri', '1', '2 µm'],
                 ['dna', '2 nm', 'średnic'],
             ]),
             solution=(
                 "Od najmniejszego: cząsteczka DNA (średnica ok. 2 NANOMETRÓW — to pojedyncza "
                 "helisa), WIRUS (20–300 NM), mitochondrium (ok. 0,5–1 MIKROMETRA), komórka "
                 "BAKTERII (1–2 MIKROMETRY), komórka LUDZKA (10–100 µm). Kluczowa pomyłka: "
                 "wirus jest MNIEJSZY od bakterii, ale większy od cząsteczki DNA."
             ),
             expect="DNA 2 nm < wirus 20–300 nm < mitochondrium < bakteria 1–2 µm < komórka ludzka."),

        Task(key="wiedza-u-fizyka-szacowanie", domain="wiedza", difficulty=5, tags=["statyczna"],
             title="Wiedza: szacowanie rzędu wielkości (ultra hard)",
             prompt=(
                 'Basen ma wymiary podane w metrach: długość, szerokość i głębokość. Oszacuj, ile litrów wody się w nim mieści i ile to ton. Pokaż tok rozumowania.'
             ),
             max_tokens=700,
             evaluator=must_have([
                 ['25', '10', '2', 'iloczyn', 'mnożen'],
                 ['1000', 'litr', 'metr sześcienn'],
                 ['ton', 'tona', 'tony'],
                 ['gęstośc', 'gestosc', '1 kg'],
                 ['500', 'pięćset'],
             ]),
             solution=(
                 "Objętość to ILOCZYN wymiarów: 25 × 10 × 2 = 500 metrów sześciennych. Skoro 1 "
                 "metr sześcienny to 1000 LITRÓW, basen mieści 500 000 litrów. Woda ma GĘSTOŚĆ 1 "
                 "KG/L, więc 1 litr waży 1 kilogram: 500 000 kg = 500 TON. Tok rozumowania: "
                 "najpierw geometria (MNOŻENIE), potem przeliczenie jednostek, na końcu masa z "
                 "gęstości."
             ),
             expect="25×10×2 = 500 m³ = 500 000 L; gęstość 1 kg/L → 500 ton."),

        Task(key="wiedza-u-porownanie-skal", domain="wiedza", difficulty=5, tags=["statyczna"],
             title="Wiedza: porównanie skal astronomicznych (ultra hard)",
             prompt=(
                 "Ile razy Księżyc jest bliżej Ziemi niż Słońce? Jak to policzyć z typowych danych "
                 "i dlaczego wynik jest zaskakujący?"
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["384", "384 000", "384000", "tysięcy kilometrów", "tysiecy kilometrow"],
                 ["150", "149", "milionów", "milionow", "au"],
                 ["400", "czterysta"],
                 ["średnic", "srednic", "rozmiar", "kątow", "katow"],
                 ["zaćmien", "zacmien", "zasłani", "zaslani", "pokrywa"],
                 ["przypadek", "zbieg", "zbieżnoś", "zbieznos", "zdumiewaj"],
             ]),
             solution=(
                 "Księżyc jest średnio ok. 384 000 km od Ziemi, a Słońce ok. 150 MILIONÓW km — "
                 "czyli Słońce jest około 400 RAZY dalej. Zaskakujące jest to, że Słońce ma też "
                 "około 400 razy większą ŚREDNICĘ, więc na niebie oba ciała mają niemal ten sam "
                 "rozmiar KĄTOWY — dlatego podczas ZAĆMIENIA Księżyc niemal dokładnie ZASŁANIA "
                 "Słońce. To ZBIEG okoliczności (przypadek), a nie reguła fizyki."
             ),
             expect="384 tys. km vs 150 mln km → ~400×; Słońce też ~400× większe → ten sam rozmiar kątowy."),

        Task(key="wiedza-u-jednostki-pochodne", domain="wiedza", difficulty=5, tags=["statyczna"],
             title="Wiedza: jednostki pochodne i ich sens (ultra hard)",
             prompt=(
                 'Jak powiązane są jednostki: niuton, dżul i wat? Zilustruj to przykładem podniesienia ciężarka o znanej masie na wysokość jednego metra w różnym czasie.'
             ),
             max_tokens=1200,
             evaluator=must_have([
                 ['kg·m/s', 'kg*m/s', 'siła to'],
                 ['energia', 'praca'],
                 ['moc', 'j/s', 'na sekundę'],
                 ['grawitacj', '9,8', '10 m/s'],
                 ['500', 'przyspieszeni'],
             ]),
             solution=(
                 "NIUTON (N) = kg·m/s² to jednostka SIŁY. DŻUL (J) = N·m to jednostka PRACY i "
                 "energii — siła razy droga. WAT (W) = J/S to MOC, czyli energia na SEKUNDĘ. "
                 "Przykład: podniesienie 50 kg na 1 m to praca ok. 500 J (50 kg × 10 m/s² "
                 "GRAWITACJA × 1 m). Jeśli zrobisz to w 1 SEKUNDĘ, MOC wynosi ok. 500 W — czyli "
                 "ponad pół kilowata."
             ),
             expect="N = kg·m/s² (siła), J = N·m (energia), W = J/s (moc); 50 kg na 1 m ≈ 500 J."),

        # ══════════════════════════════════════════════════════════ WEKTORY ══
        Task(key="vec-h-suma-trojkat", domain="wektory", difficulty=3, tags=["edge", "statyczna"],
             title="Wektory: nierówność trójkąta (hard)",
             prompt=(
                 "Dwa wektory mają długości 3 i 5. Jaki może być zakres długości ich sumy "
                 "i różnicy? Uzasadnij."
             ),
             max_tokens=500,
             evaluator=vector_review(must_have([
                 ["2", "8", "od 2 do 8"],
                 ["nierówność trójkąta", "nierownosc trojkata", "triangle inequality", "trójkąta"],
                 ["przeciwn", "przeciwne", "różnic", "roznicy"],
                 ["zgodne", "ten sam kierunek", "współliniow", "wspolliniow"],
             ]), 'range'),
             solution=(
                 "Długość sumy mieści się w zakresie OD 2 DO 8 (|3−5| ≤ |a+b| ≤ 3+5) — to "
                 "NIERÓWNOŚĆ TRÓJKĄTA. Maksimum jest przy wektorach ZGODNYCH (ten sam kierunek "
                 "i zwrot), minimum — gdy są PRZECIWNE. Dla RÓŻNICY |a−b| zakres jest ten sam, "
                 "tylko role się zamieniają: minimum przy zgodnych, maksimum przy przeciwnych."
             ),
             expect="|a+b| ∈ [2, 8]; max przy zgodnych, min przy przeciwnych (nierówność trójkąta)."),

        Task(key="vec-h-iloczyn-znak", domain="wektory", difficulty=3, tags=["edge", "statyczna"],
             title="Wektory: znak iloczynu skalarnego (hard)",
             prompt=(
                 "Co oznacza dodatni, a co ujemny iloczyn skalarny? Podaj interpretację geometryczną "
                 "i związek z kątem."
             ),
             max_tokens=500,
             evaluator=must_have([
                 ["cos", "cosinus"],
                 ["ostr", "ostry", "mniej niż 90", "mniej niz 90", "< 90"],
                 ["rozwart", "rozwarty", "więcej niż 90", "wiecej niz 90", "> 90"],
                 ["rzut", "projekcj", "składow", "skladow"],
             ]),
             solution=(
                 "Iloczyn skalarny to |a||b|·COS(kąta), więc jego znak zależy od cosinusa. DODATNI "
                 "oznacza kąt OSTRY (mniej niż 90°), ZERO — kąt prosty, UJEMNY — kąt ROZWARTY "
                 "(więcej niż 90°). Geometrycznie iloczyn mierzy, jak duży jest RZUT jednego "
                 "wektora na kierunek drugiego: przy kącie rozwartym rzut wypada przeciwnie."
             ),
             expect="Dodatni = kąt ostry, zero = prosty, ujemny = rozwarty; miara rzutu."),

        Task(key="vec-h-normalizacja-cel", domain="wektory", difficulty=3, tags=["edge", "statyczna"],
             title="Wektory: po co normalizować (hard)",
             prompt=(
                 "Po co normalizuje się wektor? Co się zachowuje, a co ginie, i kiedy to błąd?"
             ),
             max_tokens=500,
             evaluator=must_have([
                 ["kierunek", "zwrot", "orientacj"],
                 ["długość", "dlugosc", "jednostkow", "długość jeden"],
                 ["traci", "ginie", "zatraca", "znika", "informacj o"],
                 ["zero", "zerow", "dzielenie przez", "nie można normalizować"],
             ]),
             solution=(
                 "Normalizacja zachowuje KIERUNEK i ZWROT, a sprowadza DŁUGOŚĆ do jedynki (wektor "
                 "jednostkowy). Traci się informację o DŁUGOŚCI — jeśli długość niosła znaczenie "
                 "(np. prędkość, siła, nakład), odwracalnie jej nie odzyskasz bez zapisania "
                 "skali. Błąd przy wektorze ZEROWYM: nie da się go znormalizować, bo dzielenie "
                 "przez zero."
             ),
             expect="Zachowuje kierunek, gubi długość; wektor zerowy nie da się znormalizować."),

        Task(key="vec-v-ortogonalizacja", domain="wektory", difficulty=4, tags=["statyczna"],
             title="Wektory: ortogonalizacja Grama-Schmidta (very hard)",
             prompt=(
                 'Masz dwa liniowo niezależne wektory, ale chcesz bazę ortogonalną. Opisz metodę i wyjaśnij, dlaczego odejmujemy rzut.'
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ['gram', 'schmidt', 'ortogonalizacj'],
                 ['odejmujemy', 'odjąć', 'usuwamy'],
                 ['składową', 'skladowa', 'równoległ'],
                 ['prostopadł', 'prostopadl'],
                 ['liniowo niezależn', 'liniowo niezalezn', 'niezerow'],
             ]),
             solution=(
                 "To ORTOGONALIZACJA Grama-Schmidta: bierzemy pierwszy wektor bez zmian, a od "
                 "drugiego ODEJMUJEMY jego RZUT na pierwszy. Dzięki temu usuwamy SKŁADOWĄ "
                 "równoległą i zostaje część PROSTOPADŁA. Wzór: u2 = v2 − (v2·u1 / u1·u1)·u1. "
                 "Wymóg: wektory muszą być LINIOWO NIEZALEŻNE (i NIEZEROWE), inaczej dostaniemy "
                 "zero."
             ),
             expect="Gram-Schmidt: u2 = v2 − rzut na u1, bo odejmujemy składową równoległą."),

        Task(key="vec-v-sinus-pole", domain="wektory", difficulty=4, tags=["statyczna"],
             title="Wektory: pole z sinusa (very hard)",
             prompt=(
                 "Dlaczego pole równoległoboku to |a×b|, a nie a·b? Wyjaśnij oba wzory geometrycznie."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["sinus", "sin", "sinusem"],
                 ["cosinus", "cos", "równoległ", "rownolegl", "rzut"],
                 ["wysokość", "wysokosc", "podstawa", "base", "height"],
                 ["prostopadł", "prostopadl", "składowa prostopadła", "skladowa prostopadla"],
                 ["znika", "zero", "dla równoległych", "dla rownoleglych", "nie ma pola"],
             ]),
             solution=(
                 "Iloczyn wektorowy ma wartość |a||b|·SINUS(kąta), czyli PODSTAWA razy WYSOKOŚĆ "
                 "— dokładnie pole równoległoboku. Iloczyn skalarny daje |a||b|·COSINUS, a to "
                 "miara RZUTU (składowej równoległej), nie pola. Geometrycznie: pole zależy od "
                 "SKŁADOWEJ PROSTOPADŁEJ. Dla wektorów RÓWNOLEGŁYCH sinus jest zerem, więc "
                 "iloczyn wektorowy też jest zerem — i pole faktycznie ZNIKA."
             ),
             expect="|a×b| = |a||b|sin = podstawa × wysokość; a·b daje rzut, nie pole."),

        Task(key="vec-v-kat-vs-orientacja", domain="wektory", difficulty=4, tags=["statyczna"],
             title="Wektory: kąt a orientacja (very hard)",
             prompt=(
                 "Dwa wektory w R² i R³ — czym różni się informacja o kącie? Kiedy kąt nie "
                 "wystarcza i czego brakuje?"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["0", "180", "od 0 do 180", "zakres"],
                 ["znak", "zorientowan", "orientacj", "skrętnoś", "skretnos"],
                 ["iloczyn wektorowy", "wektorowy", "cross", "wyznacznik"],
                 ["prawo", "lewoskrętn", "lewoskretn", "prawoskrętn", "prawoskretn"],
                 ["cos", "cosinus", "kąt bez znaku", "kat bez znaku"],
             ]),
             solution=(
                 "Iloczyn skalarny daje kąt z zakresu OD 0 DO 180° i zawsze BEZ ZNAKU, bo cosinus "
                 "jest parzysty — nie odróżnia obrotu w lewo od obrotu w prawo. W R² informację "
                 "o ZORIENTOWANIU niesie WYZNACZNIK (2D odpowiednik iloczynu wektorowego), a w R³ "
                 "— ILOCZYN WEKTOROWY: jego zwrot mówi, czy układ jest PRAWOSKRĘTNY czy "
                 "LEWOSKRĘTNY. Dlatego sam kąt nie wystarcza, gdy ważny jest SKRĘTNOŚĆ."
             ),
             expect="Kąt z cosinusa jest w [0,180] i bez znaku; orientację daje wyznacznik/iloczyn wektorowy."),

        Task(key="vec-u-baza-zmiana", domain="wektory", difficulty=5, tags=["statyczna"],
             title="Wektory: współrzędne w innej bazie (ultra hard)",
             prompt=(
                 "Wektor ma współrzędne (2, 1) w bazie standardowej. Jak znaleźć jego "
                 "współrzędne w bazie złożonej z wektorów (1,1) i (1,−1)? Opisz metodę."
             ),
             max_tokens=700,
             evaluator=vector_review(must_have([
                 ["układ równań", "uklad rownan", "rozwiąż", "rozwiaz", "niewiadom"],
                 ["macierz", "macierzy", "odwrotn", "odwrotność"],
                 ["a(1,1)", "α", "alfa", "współczynnik", "wspolczynnik"],
                 ["b(1,−1)", "beta", "β", "drugi współczynnik"],
                 ["3/2", "1,5", "półtora", "poltora"],
                 ["1/2", "0,5", "połow", "polow"],
             ]), 'basis'),
             solution=(
                 "Trzeba rozwiązać UKŁAD RÓWNAŃ: (2,1) = α(1,1) + β(1,−1). Z pierwszej "
                 "współrzędnej α + β = 2, z drugiej α − β = 1. Dodając: 2α = 3, więc α = 3/2 "
                 "(1,5), a β = 1/2 (0,5). Formalnie to mnożenie przez MACIERZ odwrotną bazy. "
                 "Współrzędne w nowej bazie to (3/2, 1/2)."
             ),
             expect="Układ α+β=2, α−β=1 → (α, β) = (3/2, 1/2); formalnie macierz odwrotna bazy."),

        Task(key="vec-u-objętość-tetraedru", domain="wektory", difficulty=5, tags=["statyczna"],
             title="Wektory: objętość czworościanu (ultra hard)",
             prompt=(
                 "Jak policzyć objętość czworościanu rozpiętego na trzech wektorach z jednego "
                 "wierzchołka? Wyjaśnij związek z równoległościanem."
             ),
             max_tokens=1250,
             evaluator=must_have([
                 ["1/6", "jedna szósta", "jednej szóstej", "szóst"],
                 ["1/3", "jedna trzecia", "trzecia"],
                 ["równoległościan", "rownolegloscian", "parallelepiped"],
                 ["iloczyn mieszany", "mieszany", "mieszanego"],
                 ["wyznacznik", "determinant"],
                 ["wartość bezwzględn", "wartosc bezwzgledn", "moduł", "modul"],
             ]),
             solution=(
                 "Objętość czworościanu to 1/6 WARTOŚCI BEZWZGLĘDNEJ ILOCZYNU MIESZANEGO trzech "
                 "wektorów: V = |a·(b×c)| / 6. Skąd: iloczyn mieszany daje objętość "
                 "RÓWNOLEGŁOŚCIANU, a czworościan ma objętość 1/3 graniastosłupa o tej samej "
                 "podstawie, co daje 1/6. Geometrycznie iloczyn mieszany to WYZNACZNIK macierzy "
                 "z wektorów w kolumnach, więc trzeba wziąć MODUŁ, żeby objętość była dodatnia."
             ),
             expect="V = |a·(b×c)|/6 — szósta część równoległościanu; wyznacznik w module."),

        Task(key="vec-u-prostopadlosc-wielowymiar", domain="wektory", difficulty=5, tags=["statyczna"],
             title="Wektory: dopełnienie ortogonalne w R⁴ (ultra hard)",
             prompt=(
                 "W R⁴ masz podprzestrzeń rozpiętą na dwóch wektorach. Jak znaleźć wymiar jej "
                 "dopełnienia ortogonalnego i jak je opisać?"
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["rząd", "rzęd", "rzed", "rank"],
                 ["4 − r", "4 - r", "4-r", "4 − rank", "4 - rank", "n − r", "n - r", "n-r"],
                 ["jądr", "jadr", "kernel", "null space", "przestrzeń zerowa"],
                 ["układ jednorodny", "uklad jednorodny", "= 0", "=0", "ax = 0", "ax=0"],
             ]),
             solution=(
                 "Nie zakładając niezależności, nie da się podać jednej liczby. "
                 "Utwórz macierz A, której wierszami są oba wektory; niech r = rank(A). "
                 "Wymiar dopełnienia to 4 - r, a samo dopełnienie to jądro układu "
                 "jednorodnego Ax = 0, czyli a·x = 0 i b·x = 0. Dla dwóch wektorów "
                 "niezależnych r = 2 i wymiar wynosi 2; dla dwóch identycznych niezerowych "
                 "r = 1 i wymiar wynosi 3; dla dwóch zerowych r = 0 i wymiar wynosi 4."
             ),
             expect="Wymiar 4 − rank(A); dopełnienie to jądro układu Ax = 0. Wynik 2 wymaga niezależności."),
    ]

    register(zadania)
