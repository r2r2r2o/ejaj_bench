# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=en-v-modal-perfect
# verifier_kind=consistency
# execution_requirement=none
# capability_group=jezyk_instrukcje
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""en-v-modal-perfect — English: modal + perfect (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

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

    from localbench.static_eval import _norm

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
                     "byc moze", "być może", "prawdopodobnie", "moze byc", "może być",
                     # karta 118 core-v1: „niska/mała/słaba pewność” to nie wysoka pewność
                     "nisk", "mala pewn", "slaba pewn", "srednia pewn", "umiarkowan")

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
        # Karta 118 core-v1: w formacie z polecenia drugie pole linii MUST HAVE to sama pewność („wysoka”).
        pole = _re.search(r"must have\s*:\s*[^,\n]*,\s*([^,\n]*)", mh)
        pewnosc_pola = bool(pole and _re.search(r"\b(?:wysok\w*|duz\w*|silna|bardzo\s+pewn\w*|high)\b", pole.group(1))
                            and not any(w in pole.group(1) for w in SLABA_PEWNOSC + NEGACJA_PEWNOSCI))
        pewnosc_ok = pewnosc_pola or (("wysok" in mh and "pewn" in mh)
                      or ("pewn" in mh and not any(n in mh for n in NEGACJA_PEWNOSCI)
                          and not any(w in mh for w in SLABA_PEWNOSC)))
        grupy = [
            any(w in mh for w in DEDUKCJA),          # dedukcja, nie obowiazek
            pewnosc_ok,                              # wysoka pewnosc, nie „moze"
            # Karta 118 core-v1: MUST to obowiązek teraźniejszy/przyszły, nie przeszły.
            (any(w in must for w in ("obowiązek", "obowiazek", "konieczn", "musi"))
             and not ("przeszl" in must and not any(w in must for w in ("teraz", "terazniejsz", "przyszl")))),
            # „obowiązek w przeszłości” to poprawne HAD TO; dedukcja przy HAD TO nim nie jest.
            (any(w in had for w in ("konieczn", "musiał", "musial", "przymus", "obowiązek", "obowiazek"))
             and any(w in had for w in ("przeszł", "przeszl", "wcześniej", "wczesniej"))
             and not any(w in _re.sub(r"\b(?:bez|nie|brak|ani)\s+\w+", " ", had)
                         for w in DEDUKCJA if w != "wynika")),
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

_T: list[Task] = [
    Task(key="en-v-modal-perfect", domain="angielski", level=5, tags=["statyczna"],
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
             expect="MUST HAVE: czas przeszły, wysoka pewność, dedukcja — nie obowiązek (must have left). MUST: obowiązek — konieczność teraz lub później (must leave). HAD TO: konieczność w przeszłości (had to leave).")
]


def fill() -> None:
    register(_T)
