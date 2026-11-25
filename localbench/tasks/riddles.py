"""Zagadki logiczne, wierszowane i pułapki na szybkie (błędne) rozumowanie."""
from __future__ import annotations

import re

from . import Task, number_is, register

_T: list[Task] = []


def fill() -> None:
    register(_T)


_T += [
    Task(
        key="zagadka-bocian", domain="logika", difficulty=2, lang="pl", tags=["zagadka"],
        title="Zagadka: bocian i szpak",
        prompt=(
            "A było to tak:\n"
            "Bociana dziobał szpak,\n"
            "A potem była zmiana\n"
            "I szpak dziobał bociana.\n"
            "Były trzy takie zmiany.\n"
            "Ile razy był szpak dziobany?\n\n"
            "Odpowiedz w formacie `Odpowiedź: <liczba>` oraz krótko uzasadnij."
        ),
        max_tokens=350,
        evaluator=lambda text, _r=(""): _eval_bocian(text),
        expect=("0 razy — zmiana dotyczy tylko szyku zdania, nie ról: to szpak przez cały czas dziobał bociana, "
                "a bocian nigdy nie dziobał szpaka."),
        solution=(
            "Odpowiedź: 0 razy.\n"
            "Zmiana dotyczy wyłącznie szyku zdania, a nie tego, kto kogo dziobie: podmiotem przez cały czas jest "
            "szpak, a dopełnieniem bocian. Zdanie \"Bociana dziobał szpak\" i zdanie \"Szpak dziobał bociana\" "
            "opisują dokładnie tę samą sytuację. Niezależnie od liczby takich zmian to bocian jest dziobany, "
            "a szpak — nigdy."
        ),
    ),
    Task(
        key="zagadka-sprzedawca", domain="logika", difficulty=2, lang="pl", tags=["zagadka"],
        title="Zagadka: czapka i kurtka",
        prompt=(
            "Czapka i kurtka kosztują razem 110 zł. Kurtka jest o 100 zł droższa od czapki. "
            "Ile kosztuje czapka? Format: `Czapka: <kwota> zł`."
        ),
        max_tokens=250,
        evaluator=number_is(5),
        expect="5 zł (kurtka 105 zł)",
    ),
    Task(
        key="zagadka-slimaki", domain="logika", difficulty=3, lang="pl", tags=["zagadka"],
        title="Zagadka: ślimak na studni",
        prompt=(
            "Ślimak wspina się po ścianie studni głębokiej na 10 m. W ciągu dnia wchodzi 3 m, w nocy zsuwa się "
            "2 m. Po ilu dniach wyjdzie ze studni? Format: `Dni: <liczba>`."
        ),
        max_tokens=300,
        evaluator=number_is(8),
        expect="8 dni (7 dni po 1 m + dzień 8: 3 m)",
    ),
    Task(
        key="zagadka-wiek", domain="logika", difficulty=3, lang="pl", tags=["zagadka"],
        title="Zagadka: wiek córek",
        prompt=(
            "Ojciec ma 40 lat, syn 10. Za ile lat ojciec będzie dokładnie dwa razy starszy od syna? "
            "Format: `Za: <liczba> lat`."
        ),
        max_tokens=300,
        evaluator=number_is(20),
        expect="20 lat (60 i 30)",
    ),
    Task(
        key="zagadka-swiece", domain="logika", difficulty=2, lang="pl", tags=["zagadka"],
        title="Zagadka: świece i przeciąg",
        prompt=(
            "W pokoju pali się 10 świec. Przez okno zdmuchnęło 3 świece, a potem jeszcze 2. Wieczorem zostało "
            "5 świec. Ile świec zostało rano? Odpowiedz `Rano: <liczba>` i uzasadnij jednym zdaniem."
        ),
        max_tokens=300,
        evaluator=lambda text, _r=(""): _eval_candles(text),
        expect="Rano: 5 — zostały tylko świece, które zgasły (5 sztuk); pozostałe spaliły się do końca.",
    ),
    Task(
        key="zagadka-krzesla", domain="logika", difficulty=3, lang="pl", tags=["zagadka"],
        title="Zagadka: spotkanie w drodze",
        prompt=(
            "Dwa pociągi dzieli 100 km, jadą naprzeciw siebie po 50 km/h. Mucha startuje z pierwszego pociągu "
            "i leci do drugiego z prędkością 75 km/h, zawraca i tak w kółko, aż pociągi się zderzą. "
            "Ile kilometrów przeleci mucha? Format: `Mucha: <liczba> km`."
        ),
        max_tokens=350,
        evaluator=lambda text, _r=(""): _eval_fly(text),
        expect="75 km (pociągi jadą do spotkania 1 h)",
    ),
    Task(
        key="zagadka-falszywa-moneta", domain="logika", difficulty=3, lang="pl", tags=["zagadka"],
        title="Zagadka: minimalna liczba ważeń",
        prompt=(
            "Masz 9 monet, jedna jest lżejsza. Waga szalkowa pozwala porównać dwie grupy. "
            "Jaka jest MINIMALNA liczba ważeń gwarantująca znalezienie fałszywej monety? Format: `Ważenia: <liczba>`."
        ),
        max_tokens=400,
        evaluator=number_is(2),
        expect="2 (3 grupy po 3 — trójkowe dzielenie)",
    ),
    Task(
        key="zagadka-wiezniowie", domain="logika", difficulty=3, lang="pl", tags=["zagadka"],
        title="Zagadka: kolor kapelusza",
        prompt=(
            "Trzej więźniowie w rzędzie mają kapelusze: A widzi B i C, B widzi C, C nie widzi nikogo. "
            "Kapelusze są 2 czarne i 3 białe. Po kolei (C pytany pierwszy) każdy mówi, czy zna swój kolor. "
            "C mówi 'nie wiem', B mówi 'nie wiem'. Czy A zawsze może ustalić swój kolor? Wyjaśnij."
        ),
        max_tokens=350,
        evaluator=lambda text, _r=(""): _eval_hats(text),
        expect="A: nie da się zawsze ustalić; przy dwóch czarnych kapeluszach A wie, że ma biały.",
    ),
    Task(
        key="zagadka-kompas-przeklenstwo", domain="logika", difficulty=3, lang="pl", tags=["zagadka"],
        title="Pułapka: szybkie wnioskowanie",
        prompt=(
            "W koszyku jest 5 jabłek. Bierzesz 3. Ile jabłek MASZ? Odpowiedz jednym krótkim zdaniem."
        ),
        max_tokens=300,
        evaluator=lambda text, _r=(""): _eval_apples(text),
        expect="3 (bo tyle wziąłeś)",
    ),
]


# ---------------------------------------------------------------- evaluatory
def _eval_bocian(text: str) -> tuple[float, str]:
    """Poprawnie: 0 razy. „Zmiana” dotyczy tylko szyku zdania — role się nie zmieniają."""
    body = (text or "").lower()
    if not body.strip():
        return 0.0, "pusta odpowiedź"
    m = re.search(r"(?:odpowiedź|odpowiedz|wynik)\s*:?\s*(\d+)", body)
    head = int(m.group(1)) if m else None
    if head is None:
        # brak jawnego formatu — szukamy samodzielnego zera
        head = 0 if re.search(r"\b0\b|\bzero\b|\bani razu\b|\bnigdy\b", body) else None
    reason = any(k in body for k in ("szyk", "kolejność", "kolejnosc", "te sama sytuacj", "tę samą sytuacj",
                                     "tej samej sytuacji", "podmiot", "role", "nie zmienia się kto",
                                     "nigdy nie był dziobany", "tylko forma", "strona zdania"))
    if head == 0 and reason:
        return 1.0, "poprawnie: 0 razy + uzasadnienie (zmiana tylko w szyku zdania)"
    if head == 0:
        return 0.7, "dobra liczba (0), brak uzasadnienia"
    if head in (3, 6, 9):
        return 0.0, f"błąd: {head} — policzono 'zmiany' jako dziobnięcia szpaka (rola się nie odwraca)"
    return 0.0, f"oczekiwano 0, jest {text.strip()[:80]!r}"


def _eval_candles(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    # Treść zadania mówi „Wieczorem zostało 5 świec" i „Odpowiedz `Rano: <liczba>`",
    # więc ani „5", ani „5 świec" nie są odpowiedzią — dowodem jest DOPIERO
    # „Rano: 5" (odpowiedź na pytanie) plus uzasadnienie o zgaszonych świecach.
    m = re.search(r"rano\s*:?\s*\**?\s*(\d+)", body)
    has_reason = any(k in body for k in ("zgasł", "zgasl", "spalił", "spalil", "zgasił",
                                         "nie palą", "nie spalil", "nie spalił"))
    if not m:
        return 0.0, "brak odpowiedzi w formacie Rano: <liczba>"
    value = int(m.group(1))
    if value == 5 and has_reason:
        return 1.0, "5 + poprawne uzasadnienie (zgaszone świece ocalały)"
    if value == 5:
        return 0.66, "dobra liczba, brak uzasadnienia (zgaszone świece nie spłonęły)"
    return 0.0, f"oczekiwano 5 (zgaszone), jest {text.strip()[:80]!r}"


def _eval_fly(text: str) -> tuple[float, str]:
    import re as _re

    body = (text or "").lower()
    # Treść zadania zawiera „75 km/h" (prędkość muchy), więc SAMA LICZBA 75 nie może
    # być dowodem — trzeba ją podać jako DYSTANS muchy: po „Mucha:" albo przy „km".
    m = _re.search(r"mucha\s*:?\s*\**?\s*(\d+(?:[.,]\d+)?)", body)
    if m and abs(float(m.group(1).replace(",", ".")) - 75.0) < 1e-6:
        return 1.0, "75 km — poprawnie (czas do zderzenia 1 h × 75 km/h)"
    if _re.search(r"(?:przeleci|przelatuje|przeleciała|przeleciala|lącznie|łącznie)\D{0,12}75", body):
        return 1.0, "75 km — poprawnie (wielkość opisana słownie)"
    return 0.0, f"oczekiwano 75 km jako DYSTANSU muchy, jest: {text.strip()[:80]!r}"


def _eval_hats(text: str) -> tuple[float, str]:
    from ..static_eval import must_have
    conclusion = ["nie da się ustalić", "nie da sie ustalic", "nie zawsze", "nie można ustalić", "nie mozna ustalic", "nie da się jednoznacznie"]
    if not any(x in (text or "").lower() for x in conclusion):
        return 0.0, "brak wniosku o niejednoznaczności"
    return must_have([conclusion, ["biały", "bialy", "białe", "biale"],
                      ["czarny", "czarne", "czarnych"]])(text)


def _eval_apples(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    # Treść zadania mówi „Bierzesz 3", więc SAMA liczba 3 nic nie dowodzi —
    # trzeba odpowiedzieć, że MASZ 3 (a nie 2, które zostały w koszyku).
    if re.search(r"\bmasz\b\D{0,12}\b3\b|\b3\b\D{0,12}\b(?:bo|gdyż|gdyz|tyle,? ile)\b", body):
        return 1.0, "3 — poprawnie (masz tyle, ile wziąłeś)"
    if re.search(r"\bmam\b\D{0,12}\b2\b|zosta(?:ły|ly)\s*2", body):
        return 0.0, "błąd: 2 (to pozostałe w koszyku, nie twoje)"
    return 0.0, f"oczekiwano odpowiedzi 'masz 3', jest {text.strip()[:80]!r}"
