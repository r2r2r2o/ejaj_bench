"""Wiedza o programowaniu, wzorce, architektura, GIT, HTTP, testowanie, wydajność + kod konceptualny."""
from __future__ import annotations

from . import Task, any_group, contains_all, matches, register

_T: list[Task] = []


def fill() -> None:
    register(_T)


_T += [
    Task(
        key="prog-solid", domain="programowanie", difficulty=2, lang="pl",
        title="Zasady SOLID",
        prompt=(
            "Wyjaśnij jednym zdaniem każdą z zasad SOLID, każda w nowej linii, z literą: S, O, L, I, D."
        ),
        max_tokens=400,
        evaluator=any_group([
            ["odpowiedzialno"],
            ["otwart", "rozszerzan", "zamknięt", "zamkniet"],
            ["liskov", "podtyp", "zastąpi"],
            ["interfejs", "interfejsów", "wąsk", "was"],
            ["odwrócenie zależności", "odwrocenie zaleznosci", "abstrakcj", "zależności"],
        ]),
        expect=("S: jedna odpowiedzialność. O: otwarta na rozszerzenia. L: Liskov – podtyp zastępuje bazę. "
                "I: interfejsy wąskie. D: odwrócenie zależności."),
    ),
    Task(
        key="prog-git", domain="programowanie", difficulty=2, lang="pl",
        title="Git: praktyczne scenariusze",
        prompt=(
            "Odpowiedz krótko, komendami:\n"
            "1) Jak cofnąć OSTATNI commit, zachowując zmiany w plikach?\n"
            "2) Jak przenieść 3 ostatnie commity na inną gałąź?\n"
            "3) Jak sprawdzić, kto ostatnio zmienił konkretną linię pliku?"
        ),
        max_tokens=400,
        evaluator=any_group([["reset --soft", "reset soft"], ["cherry-pick", "rebase", "reset --hard", "branch"], ["blame"]]),
        expect="git reset --soft HEAD~1 / cherry-pick lub rebase / git blame",
    ),
    Task(
        key="prog-http", domain="programowanie", difficulty=2, lang="pl",
        title="HTTP: kody i semantyka",
        prompt=(
            "Do czego służą kody HTTP: 301, 401, 403, 429? Podaj po jednym zdaniu + przykładzie użycia.\n"
            "Format: cztery linie `KOD: wyjaśnienie`."
        ),
        max_tokens=600,
        evaluator=any_group([["301"], ["401"], ["403"], ["429"]]),
        expect="301: trwałe przekierowanie, 401: brak uwierzytelnienia, 403: brak uprawnień, 429: rate limit.",
    ),
    Task(
        key="prog-wzorce", domain="programowanie", difficulty=2, lang="pl",
        title="Wzorce projektowe",
        prompt=(
            "Dopasuj wzorzec do sytuacji (litera wzorca):\n"
            "1) Potrzebujesz jednej instancji konfiguracji w całej aplikacji.\n"
            "2) Chcesz podmieniać algorytm sortowania w locie.\n"
            "3) Obiekt ma złożoną budowę z wieloma opcjonalnymi polami.\n"
            "A. Builder  B. Strategy  C. Singleton\n"
            "Format: `1-LITERA, 2-LITERA, 3-LITERA`."
        ),
        max_tokens=200,
        evaluator=matches(r"1\s*[-–]\s*c\s*,?\s*2\s*[-–]\s*b\s*,?\s*3\s*[-–]\s*a"),
        expect="1-C, 2-B, 3-A",
    ),
    Task(
        key="prog-big-o", domain="programowanie", difficulty=2, lang="pl",
        title="Złożoność obliczeniowa",
        prompt=(
            "Podaj złożoność czasową (notacja O) dla: (1) wyszukiwanie binarne w posortowanej tablicy, "
            "(2) dodanie elementu na początek listy w Pythonie (`list.insert(0, x)`), "
            "(3) sprawdzenie obecności klucza w słowniku (dict).\n"
            "Format: `1) ..., 2) ..., 3) ...`."
        ),
        max_tokens=250,
        evaluator=lambda text, _r=(""): _eval_big_o(text),
        expect="O(log n) / O(n) / O(1)",
    ),
    Task(
        key="prog-testowanie", domain="programowanie", difficulty=2, lang="pl",
        title="Testowanie i piramida testów",
        prompt=(
            "Czym różni się test jednostkowy od integracyjnego? Podaj po jednym przykładzie dla każdego "
            "i wyjaśnij, dlaczego nie należy testować jednostkowo warstwy HTTP. Maksymalnie 5 zdań."
        ),
        max_tokens=400,
        evaluator=any_group([["jedn"], ["integra"], ["http", "sieci", "powol", "kruche", "mock"]]),
        expect=("Test jednostkowy sprawdza jedną funkcję w izolacji, np. walidację emaila. Test integracyjny "
                "sprawdza współdziałanie, np. zapis do bazy. Warstwy HTTP nie testujemy jednostkowo, bo jest wolna, "
                "krucha i zależna od sieci."),
    ),
    Task(
        key="prog-baza-danych", domain="programowanie", difficulty=3, lang="pl",
        title="Bazy danych: N+1 i transakcje",
        prompt=(
            "Wyjaśnij: (1) problem N+1 zapytań i jak go rozwiązać, (2) czym są poziomy izolacji transakcji "
            "i dlaczego READ COMMITTED wciąż dopuszcza anomalie. Maksymalnie 5 zdań."
        ),
        max_tokens=450,
        evaluator=any_group([["n+1", "n + 1"], ["join", "eager", "batch", "prefetch", "include"], ["izolacj"], ["niepowtarzaln", "phantom", "read committed", "anomali"]]),
        expect="N+1 → join/eager; izolacje; phantom/dirty read",
    ),
    Task(
        key="prog-bezpieczenstwo", domain="programowanie", difficulty=3, lang="pl",
        title="Bezpieczeństwo aplikacji",
        prompt=(
            "Podaj, jak zapobiegać: (1) SQL injection, (2) XSS w aplikacji webowej, (3) przechowywaniu haseł. "
            "Po jednym konkretnym sposobie dla każdego, maksymalnie 3 zdania."
        ),
        max_tokens=400,
        evaluator=any_group([["parametr", "prepared"], ["escap", "sanitiz", "csp", "encode"], ["bcrypt", "argon", "hash", "scrypt"]]),
        expect="parametryzacja / escapowanie+CSP / bcrypt+hash",
    ),
    Task(
        key="prog-async", domain="programowanie", difficulty=3, lang="pl",
        title="Współbieżność: async vs wątki",
        prompt=(
            "Czym różni się model async/await od wątków? W jakim przypadku async jest lepszy, a kiedy gorszy? "
            "Maksymalnie 4 zdania, konkretnie."
        ),
        max_tokens=350,
        evaluator=any_group([["i/o", "sieci", "dysk", "blokuj", "blokując"], ["goryl", "cpu", "oblicze", "wątk", "watk", "proces"]]),
        expect="async dla I/O, wątki/procesy dla CPU-bound",
    ),
    Task(
        key="prog-api-design", domain="programowanie", difficulty=3, lang="pl",
        title="Projekt API REST",
        prompt=(
            "Zaprojektuj 3 endpointy REST do zarządzania zadaniami (tasks): lista z filtrowaniem po statusie, "
            "utworzenie, zmiana statusu. Podaj metodę, ścieżkę i kody odpowiedzi."
        ),
        max_tokens=600,
        evaluator=lambda text, _r=(""): _eval_rest(text),
        expect="GET /tasks?status=, POST /tasks, PATCH /tasks/{id}",
    ),
    Task(
        key="prog-debug-strategia", domain="programowanie", difficulty=2, lang="pl",
        title="Strategia debugowania",
        prompt=(
            "Aplikacja produkcyjna zwraca błędne dane tylko u 1% użytkowników i tylko w piątki po 22:00. "
            "Podaj 4 konkretne kroki diagnozy w kolejności, każdy w osobnej linii."
        ),
        max_tokens=450,
        evaluator=any_group([["log"], ["metryk", "monitor", "repro"], ["dane", "warunk", "środowisk", "srodowisk"], ["izol", "hipotez", "bisekcj", "test"]]),
        expect=("1) Przejrzeć logi i metryki z okna 22:00. 2) Spróbować reprodukcji na danych z piątku. "
                "3) Wyizolować zmienną środowiskową. 4) Postawić hipotezę i zweryfikować testem."),
    ),
    Task(
        key="prog-czyszczenie-kodu", domain="programowanie", difficulty=3, lang="pl",
        title="Refaktoryzacja (review kodu)",
        prompt=(
            "Wskaż trzy problemy w kodzie i zaproponuj poprawki (każda w osobnej linii, krótko):\n\n"
            "```python\n"
            "def f(l):\n"
            "    r = []\n"
            "    for i in range(len(l)):\n"
            "        if l[i] != None:\n"
            "            r.append(l[i] * 2)\n"
            "    return r\n"
            "```"
        ),
        max_tokens=700,
        evaluator=lambda text, _r=(""): _eval_review(text),
        expect="nazwy, Python idiom, 'is not None'",
    ),
]


def _eval_big_o(text: str) -> tuple[float, str]:
    body = (text or "").lower().replace(" ", "")
    checks = [
        any(k in body for k in ("log", "logarytm")),
        any(k in body for k in ("o(n)", "on)", "o (n)")),
        any(k in body for k in ("o(1)", "o1)")),
    ]
    return sum(checks) / 3, f"1={checks[0]}, 2={checks[1]}, 3={checks[2]}"


def _eval_rest(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    get_list = "get" in body and "tasks" in body
    post_create = "post" in body and "tasks" in body
    patch_update = any(k in body for k in ("patch", "put")) and any(k in body for k in ("{id}", ":id", "/tasks/"))
    codes = any(k in body for k in ("200", "201", "204"))
    score = (0.3 * get_list + 0.25 * post_create + 0.25 * patch_update + 0.2 * codes)
    return score, f"GET lista={get_list}, POST={post_create}, aktualizacja={patch_update}, kody={codes}"


def _eval_review(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    names = any(k in body for k in ("nazw", "czyteln", "l jako", "zmiennej", "l  →", "l:"))
    idiom = any(k in body for k in ("enumerate", "for x in", "list comprehension", "wyrażenie listowe", "komprehensja", "python idiom"))
    none_cmp = any(k in body for k in ("is not none", "is none", "== none", "porównani", "porownani"))
    score = (names + idiom + none_cmp) / 3
    return score, f"nazwy={names}, idiom={idiom}, 'is not None'={none_cmp}"
