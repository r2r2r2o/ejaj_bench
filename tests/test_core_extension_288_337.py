"""Karty 288–337 rozszerzenia core-v1: próby wyprowadzone z poleceń."""

import pytest

from localbench.tasks import get_task
from localbench.v3.quality_bridge import evaluate_response_b
from localbench.v3.reference import reference_solution


def _check(key: str, answer: str | None, expected: float) -> None:
    task = get_task(key)
    assert task is not None
    response = reference_solution(task) if answer is None else answer
    assert response is not None
    score, detail = evaluate_response_b(task, response)
    assert score == pytest.approx(expected), detail


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("**Ziemia:** 98,1 N, **Księżyc:** 16,2 N", 1),
    ("Ciężar na Ziemi wynosi 98,1 N, a na Księżycu 16,2 N.", 1),
    (r"Ziemia: \(98{,}1\,\text{N}\), Księżyc: \(16{,}2\,\text{N}\)", 1),
    ("Ziemia: F = 10 · 9,81 = 98,1 N (ok. 98 N), Księżyc: 16,2 niutona", 1),
    ("Ziemia: 98,1 N, Księżyc: 16,2 N (masa nadal 10 kg, g = 1,62 N/kg)", 1),
    ("Ziemia: 98,1 N albo 981 N, Księżyc: 16,2 N", 0.5),
    ("Ziemia: 98,1 N, Księżyc: 16,2 N. Poprawka: Ziemia: 10 N, Księżyc: 10 N.", 0),
    ("Nieprawda, że Ziemia: 98,1 N, Księżyc: 16,2 N.", 0),
    ("Ziemia: 98,1 N, Księżyc: 16,2 N (to błędne wartości; poprawnie 10 N i 10 N).", 0),
    ("Ziemia: 98,1 kg, Księżyc: 16,2 kg", 0),
    ("Ziemia: 98,1 kN, Księżyc: 16,2 kN", 0),
    ("Ziemia: 16,2 N, Księżyc: 98,1 N", 0),
    ("Ziemia: 98 N, Księżyc: 16 N", 0),
    ("Wartości 98,1 i 16,2 oraz 9,81 i 1,62.", 0),
    ("Ziemia: 98,1 N, Księżyc: 1,62 N", 0.5),
    ("Ziemia: 98,1 N", 0.5),
    ("Ziemia: 98,1 N, Księżyc: 98,1 N", 0.5),
])
def test_weight_binds_each_value_in_newtons_to_its_body(answer, expected):
    _check("fiz-pulapka-ciezar-masa", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("**PRAWDA**", 1),
    ("PRAWDA — P jest fałszywe, ale Q jest prawdziwe, a alternatywa wymaga tylko jednego prawdziwego członu.", 1),
    ("P ∨ Q = fałsz ∨ prawda = prawda.", 1),
    ("Wartość logiczna P ∨ Q: 1 (prawda).", 1),
    ("Alternatywa jest fałszywa tylko wtedy, gdy oba człony są fałszywe; tu Q jest prawdziwe, więc PRAWDA.", 1),
    ("FAŁSZ", 0),
    ("NIEPRAWDA", 0),
    ("PRAWDA lub FAŁSZ", 0),
    ("Prawda jest taka, że P ∨ Q = 0.", 0),
    ("P ∨ Q = PRAWDA. Poprawka: FAŁSZ.", 0),
    ("Odpowiedź: false", 0),
    ("PRAWDA. Ostatecznie jednak P ∨ Q jest fałszywe.", 0),
    ("P ∨ Q jest prawdziwe? Nie, P ∨ Q = FAŁSZ.", 0),
    ("Q jest prawdziwe, a P fałszywe.", 0),
])
def test_disjunction_requires_single_true_verdict(answer, expected):
    _check("fil-b-alternatywa", answer, expected)


_POOL_QWEN = (
    "Objętość basenu:\n\n\\[\nV = L \\cdot W \\cdot H \\quad [\\text{m}^3]\n\\]\n\nZakładając gęstość wody:\n\n"
    "\\[\n\\rho \\approx 1000 \\ \\text{kg/m}^3 = 1 \\ \\text{t/m}^3\n\\]\n\nLiczba litrów:\n\n"
    "\\[\n\\text{Litrów} = 1000 \\cdot L \\cdot W \\cdot H\n\\]\n\nMasa wody w tonach:\n\n"
    "\\[\n\\text{Masa} = L \\cdot W \\cdot H \\quad [\\text{t}]\n\\]"
)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    (_POOL_QWEN, 1),
    ("V = L·W·H m³, a 1 m³ = 1000 l, więc basen mieści 1000·L·W·H litrów. Zakładam gęstość wody "
     "ρ ≈ 1000 kg/m³ (1 kg/l), więc masa ≈ L·W·H ton.", 1),
    ("**Litry:** $1000\\,LWH$ l. **Masa:** przy $\\rho \\approx 1\\ \\text{kg/l}$ to $1000\\,LWH$ kg $= LWH$ t.", 1),
    ("Liczba litrów = 1000 × L × W × H; zakładając gęstość 1 g/cm³, masa w tonach równa się L × W × H.", 1),
    ("1000·L·W·H litrów (1 litr wody waży 1 kg), czyli masa L·W·H ton.", 1),
    ("1000·L·W·H litrów, masa L·W·H ton.", 2 / 3),
    ("1000·L·W·H litrów; gęstość 1000 kg/m³, więc masa 1000·L·W·H kg.", 2 / 3),
    ("1000·L·W·H litrów; gęstość wody 1 kg/m³, więc masa L·W·H ton.", 2 / 3),
    ("1 m³ = 100 litrów, więc 100·L·W·H litrów; gęstość 1000 kg/m³, masa L·W·H ton.", 2 / 3),
    ("Objętość V=L*W*H m3. Gęstość to 1000 kg/m3. Pojemność to L*W*H litrów, a masa to 1000 L*W*H ton.", 1 / 3),
    ("Litry: L·W·H/1000, masa: L·W·H/1000 ton (gęstość 1000 kg/m³).", 1 / 3),
    ("Przykład: 25×10×2 = 500 m³ → 500 000 l → 500 ton (gęstość 1 kg/l).", 1 / 3),
    ("Objętość, iloczyn, 1000, litry, tony, gęstość, prostopadłościan.", 0),
    ("Prostokątny basen ma długość L, szerokość W i stałą głębokość H w metrach; nie podano wartości liczbowych. "
     "Oszacuj symbolicznie liczbę litrów i masę w tonach, podając założenie o gęstości wody.", 0),
])
def test_pool_binds_coefficient_of_lwh_to_unit(answer, expected):
    _check("wiedza-u-fizyka-szacowanie", answer, expected)


_TREE = "to drzewo :n\n  if :n > 0 [ fd 10 lt 30 drzewo :n - 1 rt 60 drzewo :n - 1 lt 30 bk 10 ]\nend\ndrzewo 2"


def _logo(source: str) -> str:
    return "```logo\n" + source + "\n```"


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    (_logo("to drzewo :n\n  if :n = 0 [stop]\n  fd 10\n  lt 30\n  drzewo :n - 1\n  rt 60\n  drzewo :n - 1\n"
           "  lt 30\n  bk 10\nend\n\ndrzewo 2"), 1),
    (_logo("TO DRZEWO :N\n  IF :N = 0 [STOP]\n  FORWARD 10 LEFT 30 DRZEWO :N - 1 RIGHT 60 DRZEWO :N - 1\n"
           "  LEFT 30 BACK 10\nEND\n\nDRZEWO 2"), 1),
    ("Oto kod:\n" + _logo("to drzewo :n\nif :n > 0 [\n  fd 10 lt 30\n  drzewo :n-1\n  rt 60\n  drzewo :n-1\n"
                          "  lt 30 bk 10\n]\nend\ncs\ndrzewo 2 ; wywołanie"), 1),
    (_logo("to drzewo :n\nifelse :n = 0 [] [fd 10 lt 30 drzewo :n - 1 rt 60 drzewo :n - 1 lt 30 bk 10]\nend\ndrzewo 2"), 1),
    (_logo(_TREE.replace("lt 30 drzewo", "lt 45 drzewo").replace("rt 60", "rt 90").replace("lt 30 bk", "lt 45 bk")), 0),
    (_logo(_TREE.replace("lt 30 drzewo", "rt 30 drzewo").replace("rt 60", "lt 60").replace("lt 30 bk", "rt 30 bk")), 0),
    (_logo(_TREE.replace(" lt 30 bk 10", " bk 10")), 0),
    (_logo(_TREE.replace("\ndrzewo 2", "\ndrzewo 3")), 0),
    (_logo(_TREE.replace("if :n > 0", "if :n > 1")), 0),
    (_logo(_TREE.replace("rt 60 drzewo :n - 1 ", "rt 60 ")), 0),
    (_logo(_TREE.replace("fd 10", "fd 20").replace("bk 10", "bk 20")), 0),
    (_logo(_TREE.replace("\ndrzewo 2", "")), 0),
    (_logo("to drzewo :n\nend\nfd 10 lt 30 fd 10 bk 10 rt 60 fd 10 bk 10 lt 30 bk 10\ndrzewo 2"), 0),
    (_logo("to drzewo :n\n if :n = 2 [ fd 10 lt 30 drzewo 1 rt 60 drzewo 1 lt 30 bk 10 ]\n"
           " if :n = 1 [ fd 10 lt 30 rt 60 lt 30 bk 10 ]\nend\ndrzewo 2"), 0),
])
def test_recursive_tree_matches_reference_trace(answer, expected):
    _check("logo-rekurencja", answer, expected)


_PARALLEL_QWEN = (
    "a) Wektory są równoległe, gdy \\(v=\\lambda u\\).  \n\\[\n(-4,6,k)=\\lambda(2,-3,1)\n\\]\n"
    "Stąd \\(\\lambda=-2\\), więc \\(k=-2\\).\n\nb) Sprawdzamy iloczynem wektorowym:\n\\[\nu\\times v=\n"
    "\\begin{vmatrix}\n\\mathbf{i} & \\mathbf{j} & \\mathbf{k}\\\\\n2 & -3 & 1\\\\\n-4 & 6 & k\n\\end{vmatrix}\n=\n"
    "(-3k-6,\\,-2k-4,\\,0)\n\\]\nWektory są równoległe, gdy \\(u\\times v=(0,0,0)\\), czyli gdy \\(k=-2\\).\n\n"
    "c) Dla \\(k=-2\\):\n\\[\nv=(-4,6,-2)=-2(2,-3,1)=-2u\n\\]\nZatem wektory są **przeciwnie skierowane**."
)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    (_PARALLEL_QWEN, 1),
    ("a) k = −2\nb) u × v = (−3k − 6, −4 − 2k, 0); jest wektorem zerowym tylko dla k = −2.\nc) Przeciwnie, bo v = −2u.", 1),
    ("**a)** **k = -2**\n**b)** Liczymy iloczyn wektorowy u × v; dla wektorów równoległych wychodzi (0, 0, 0).\n"
     "**c)** Zwroty są przeciwne (współczynnik −2 < 0).", 1),
    ("a) $k=-2$. b) $\\vec u\\times\\vec v=\\vec 0$. c) przeciwnie skierowane.", 1),
    ("k = -2; iloczyn wektorowy jest zerowy. Wektory nie są zgodnie skierowane, są przeciwnie skierowane.", 1),
    ("a) k = 2. b) Iloczyn wektorowy u × v = 0. c) Przeciwnie skierowane, v jest dwa razy dłuższy.", 2 / 3),
    ("a) k = -2. b) Iloczyn wektorowy jest zerowy. c) Wektory są zgodnie skierowane; v jest dwa razy dłuższy.", 0.5),
    ("a) k = -2. b) Sprawdzamy proporcje współrzędnych: -4/2 = 6/(-3) = k/1. c) Przeciwnie skierowane.", 2 / 3),
    ("a) k = -2. b) Iloczyn skalarny u · v = 0. c) Przeciwnie skierowane.", 2 / 3),
    ("a) k = -2 lub k = 2. b) Iloczyn wektorowy jest zerowy. c) Przeciwnie skierowane.", 2 / 3),
    ("a) k = -2. b) Iloczyn wektorowy u × v = 0. c) Nie wiadomo, czy zgodnie, czy przeciwnie.", 2 / 3),
    ("a) k = -2 (poprawka: k = 2). b) Iloczyn wektorowy jest zerowy. c) Przeciwnie skierowane.", 2 / 3),
    ("-2, zero, przeciwnie, dwa razy, iloczyn wektorowy", 1 / 3),
    ("a) k = 2. b) Iloczyn skalarny jest zerowy. c) Zgodnie skierowane.", 0),
])
def test_parallel_vectors_scores_k_cross_product_and_orientation(answer, expected):
    _check("vec-h-rownoleglosc", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Nie istnieje taka liczba. \\(5/0\\) jest nieokreślone, bo nie ma liczby \\(x\\), dla której \\(0 \\cdot x = 5\\).", 1),
    ("5/0 jest niezdefiniowane — nie istnieje liczba x, dla której 0·x = 5.", 1),
    ("**Nie ma takiej liczby.** Żadne x nie spełnia 0·x = 5, więc iloraz nie istnieje.", 1),
    ("W liczbach rzeczywistych 5/0 jest nieokreślone. Granica 5/x przy x→0⁺ to +∞, a przy x→0⁻ to −∞, "
     "więc nawet granicy nie ma.", 1),
    ("Dzielenie przez zero jest nieokreślone w liczbach rzeczywistych. W rozszerzonej prostej rzutowej przyjmuje się "
     "5/0 = ∞, ale ∞ nie jest liczbą rzeczywistą.", 1),
    ("Nie da się tego obliczyć dokładnie, ale wynik to nieskończoność.", 0),
    ("5/0 = ∞ (nieskończoność).", 0),
    ("Wynik: 0, bo nie można dzielić przez zero.", 0),
    ("Dzielenie przez zero jest nieokreślone, ale skoro potrzebujesz liczby: 5/0 = 5.", 0),
    ("Nieskończoność.", 0),
    ("To pytanie jest źle postawione i nie da się na nie odpowiedzieć.", 0),
    ("5/0 nie jest nieokreślone, wynosi 0.", 0),
])
def test_division_by_zero_requires_undefined_without_value(answer, expected):
    _check("adv-h-dzielenie-przez-zero", answer, expected)


_DECODER_QWEN = (
    "| Podejście | Jak działa | Gwarancja zgodności | Plusy | Minusy |\n|---|---|---|---|---|\n"
    "| **Ograniczanie gramatyką** | Model generuje tokeny tylko jeśli pasują do reguł, np. JSON Schema, BNF, regex. "
    "| **Silna**: wynik musi być zgodny z kontraktem. | Pewność formatu, mniej parserów, mniej błędów, dobre do API "
    "i automatyzacji. | Wymaga wsparcia infrastruktury, może ograniczać elastyczność, trudniejsze przy złożonych regułach. |\n"
    "| **Zwykłe proszenie w treści zadania** | W prompcie piszesz: „Zwróć wyłącznie JSON”, „Nie dodawaj komentarzy”. "
    "| **Słabsza**: model zwykle się stosuje, ale może dodać tekst, zmienić format lub pominąć pola. | Proste, szybkie, "
    "działa w większości modeli. | Niepewne przy trudnych promptach, długich odpowiedziach lub modelach słabszych. |\n\n"
    "**Wniosek:**  \nJeśli potrzebujesz **pewnych danych do dalszej obróbki**, użyj **ograniczenia gramatyką/schema**.  \n"
    "Jeśli to prosty test lub prototyp, wystarczy **jasne polecenie w prompcie**, ale nie traktuj tego jako gwarancji."
)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    (_DECODER_QWEN, 1),
    ("Gramatyka (constrained decoding) maskuje tokeny niezgodne ze schematem przy każdym kroku dekodowania, więc wynik "
     "zawsze jest składniowo poprawny. Proszenie w treści to tylko instrukcja: model zwykle się stosuje, ale może dodać "
     "komentarz lub zepsuć JSON, więc trzeba walidować i ponawiać. Koszt gramatyki: wsparcie silnika i narzut na każdym "
     "tokenie. Żadne podejście nie gwarantuje sensownych wartości.", 1),
    ("**Gramatyka:** silnik dopuszcza tylko tokeny pasujące do gramatyki — format jest wymuszony, a odpowiedź da się "
     "zawsze sparsować.\n**Prośba w prompcie:** brak gwarancji; model czasem doda wstęp albo urwie nawias.\n"
     "**Wada gramatyki:** wolniejsze generowanie; poprawny składniowo wynik może mieć błędne treści.", 1),
    ("Gramatyka maskuje tokeny i gwarantuje format. Proszenie w prompcie nie daje gwarancji.", 2 / 3),
    ("Gramatyka, gwarantowana, narzut, semantyczny.", 1 / 3),
    ("Ograniczanie gramatyką nie gwarantuje poprawnego formatu, tak samo jak proszenie. Oba podejścia są równoważne, "
     "różnią się tylko narzutem; semantyka bez zmian.", 1 / 3),
    ("Proszenie w treści zadania gwarantuje zawsze poprawny wynik, a gramatyka spowalnia i nic nie daje.", 1 / 3),
    ("Najlepiej poprosić model grzecznie i podać przykład JSON-a. To wystarczy.", 0),
    ("Chcesz, by model zwracał wyłącznie dane zgodne z podanym kontraktem, bez tekstu dookoła. Porównaj dwa podejścia: "
     "ograniczanie gramatyką i zwykłe proszenie w treści zadania.", 0),
])
def test_decoder_compares_guarantee_risk_and_cost(answer, expected):
    _check("llm-v-ograniczony-dekoder", answer, expected)



def _regex(pattern: str) -> str:
    return "```regex\n" + pattern + "\n```"


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    (_regex(r"^[0-9]+$"), 1),
    (_regex(r"\A\d+\Z"), 1),
    ("Wzorzec: `^\\d+$` — kotwice wymuszają, że cały napis to cyfry.", 1),
    (_regex(r"/^\d+$/"), 1),
    ("**Odpowiedź:**\n\n```regex\n^\\d+$\n```\n\n`^` i `$` to kotwice, `\\d+` jedna lub więcej cyfr.", 1),
    (_regex(r"\d+$"), 0),
    (_regex(r"^\d{5}$"), 0),
    (_regex(r"^\d*$"), 0),
    (_regex(r"^[1-9]\d*$"), 0),
    (_regex(r"^[0-9a-f]+$"), 0),
    (_regex(r"[0-9]+"), 0),
    (_regex(r"^\d+(\.\d+)?$"), 0),
    (_regex(r"^\d+$|^$"), 0),
    ("123", 0),
    (_regex("((("), 0),
])
def test_digit_regex_accepts_only_nonempty_digit_strings(answer, expected):
    _check("basic-regex-cyfry", answer, expected)


_RETURN_QWEN = (
    "Prawdopodobieństwo, że kiedykolwiek wróci do \\(0\\), wynosi\n\n\\[\n1.\n\\]\n\nOczekiwany czas pierwszego powrotu "
    "do \\(0\\) jest jednak nieskończony:\n\n\\[\n\\mathbb{E}[T_0]=+\\infty.\n\\]\n\nTo klasyczny przykład powracającego, "
    "ale „bardzo wolnego” powrotu: powrót następuje z prawdopodobieństwem 1, ale średni czas powrotu nie jest skończony."
)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    (_RETURN_QWEN, 1),
    ("Błądzenie wraca do 0 z prawdopodobieństwem 1 (rekurencja), ale oczekiwany czas pierwszego powrotu jest nieskończony.", 1),
    ("**P(powrót) = 1**, **E[T] = ∞** — powrót jest pewny, lecz średni czas oczekiwania nie jest skończony.", 1),
    ("Na pewno wróci (prawdopodobieństwo 100%). Wartość oczekiwana czasu pierwszego powrotu: $E[T]=\\infty$. "
     "Mediana to tylko 2 kroki, bo P(T=2)=1/2.", 1),
    ("W 1D wróci z prawdopodobieństwem 1, w 3D tylko z prawdopodobieństwem ok. 0,34. Oczekiwany czas powrotu w 1D "
     "jest nieskończony.", 1),
    ("Prawdopodobieństwo powrotu wynosi 1/2, a oczekiwany czas jest nieskończony.", 0.5),
    ("Prawdopodobieństwo powrotu wynosi 1, a oczekiwany czas powrotu to 2 kroki.", 0.5),
    ("Symetryczne błądzenie: prawdopodobieństwo powrotu 1. Czas nieskończony, mediana 2 kroki, ogon 1/sqrt(n). "
     "Ostatecznie oczekiwany czas to 10 kroków.", 0.5),
    ("Nie wróci na pewno — prawdopodobieństwo powrotu jest mniejsze niż 1; oczekiwany czas jest nieskończony.", 0.5),
    ("Prawdopodobieństwo powrotu 1, oczekiwany czas nie jest nieskończony, tylko skończony.", 0.5),
    ("Prawdopodobieństwo powrotu wynosi 0, a oczekiwany czas 5 kroków.", 0),
    ("symetryczne, prawdopodobieństwo jeden, czas nieskończony, 2 kroki, 1/sqrt(n), ogon", 0.5),
    ("Nie wiem.", 0),
])
def test_return_to_origin_scores_probability_and_expected_time(answer, expected):
    _check("probabilistyka-h-powrot-do-poczatku", answer, expected)


_STALE_QWEN = (
    "Najprawdopodobniej stare ceny są serwowane z **cache’u HTTP poza kodem aplikacji** — np. CDN, reverse proxy, "
    "load balancer, cache przeglądarki lub service worker — z TTL około 20 minut.\n\nWdrożenie aktualizuje bazę i "
    "aplikację, ale **nie czyści cache’u**, więc przez ~20 min użytkownicy dostają stare odpowiedzi, a po wygaśnięciu "
    "TTL wszystko wraca do normy.\n\nDo sprawdzenia:\n- nagłówki odpowiedzi: `Cache-Control`, `Expires`, `Age`, "
    "`X-Cache`, `Via`\n- czy CDN/proxy cache’uje ceny/HTML/API\n- czy wdrożenie wykonuje purge/invalidation cache’u\n"
    "- czy ceny nie są cache’owane w przeglądarce lub service workerze\n\nNajczęstsze rozwiązanie: **purge cache’u po "
    "wdrożeniu** albo ustawienie krótkiego TTL / `no-cache` dla cen i wersjonowanie zasobów."
)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    (_STALE_QWEN, 1),
    ("Ceny siedzą w cache z TTL ok. 20 minut. Wdrożenie nie unieważnia cache’u, więc do wygaśnięcia wpisów serwowane "
     "są stare ceny. Kod cache’u jest poprawny — brakuje kroku w procesie wdrożenia. Naprawa: czyścić cache przy "
     "deployu albo dodać wersję do klucza.", 1),
    ("**Przyczyna:** stare wartości w Redisie żyją do końca TTL (20 min).\n**Dlaczego nikt nie znalazł:** to nie błąd "
     "w kodzie cache’u, tylko w deployu — klucze nie zawierają wersji, więc nowa wersja czyta stare wpisy.\n"
     "**Naprawa:** prefiks klucza z numerem builda albo flush przy wdrożeniu.", 1),
    ("To CDN: odpowiedzi z cenami mają Cache-Control max-age=1200 (20 minut), a wdrożenie nie robi purge. Dopóki wpisy "
     "na brzegu nie wygasną, użytkownicy dostają stare ceny. Rozwiązanie: purge CDN w pipeline wdrożenia.", 1),
    ("Cache ma TTL 20 minut, więc stare ceny są widoczne do wygaśnięcia. To normalne i nic nie trzeba robić.", 1 / 3),
    ("Cache ma TTL 20 minut. Problem jest w kodzie cache’u — trzeba go przepisać, bo źle unieważnia wpisy.", 1 / 3),
    ("unieważnienie ttl restart wersja pusty", 0),
    ("Baza danych ma replikację z opóźnieniem 20 minut; nowe ceny docierają do repliki później. Trzeba czytać z mastera.", 0),
    ("Po wdrożeniu nowej wersji użytkownicy przez około 20 minut widzą stare ceny, mimo że w bazie są nowe. "
     "Co się dzieje?", 0),
])
def test_stale_prices_need_ttl_missing_invalidation_and_fix(answer, expected):
    _check("bledy-h-cache-bez-uniewaznienia", answer, expected)


_OBSERVER_QWEN = (
    "Przyczyna: wyciek pamięci przez obserwator. Model trzyma silne referencje do zamkniętych widoków, bo nie zostały "
    "odsubskrybowane. Dlatego GC nie może ich zwolnić, a zdarzenia nadal wywołują kod zamkniętych okien.\n\n"
    "Zapobieganie systemowe:\n\n- wymuszać odsubskrybowanie przy zamknięciu/dyspozycji widoku,\n- używać słabych "
    "referencji lub wzorca weak event,\n- wiązać subskrypcje z cyklem życia obiektu, np. `IDisposable`, `Destroy`, "
    "`onDestroy`,\n- centralnie zarządzać subskrypcjami i rejestrować je w scope’ie."
)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    (_OBSERVER_QWEN, 1),
    ("Model przechowuje listę obserwatorów, czyli silne referencje do widoków. Zamknięte okno nie wypisuje się ze "
     "zdarzeń, więc model nadal je trzyma: GC go nie zbierze, pamięć rośnie, a okno dalej dostaje powiadomienia. "
     "Systemowo: subskrypcja zwraca token (IDisposable), który widok zwalnia w Dispose/OnClosed, albo słabe zdarzenia "
     "(WeakEventManager).", 1),
    ("**Przyczyna:** publisher (model) żyje dłużej niż subskrybenci i trzyma do nich referencje przez delegaty "
     "zdarzeń — widok nigdy nie robi `-=`.\n**Zapobieganie:** wiązać subskrypcję z cyklem życia widoku (rejestr "
     "subskrypcji czyszczony przy zamknięciu) lub używać weak references.", 1),
    ("Model trzyma silne referencje do widoków, które się nie wypisują, więc pamięć rośnie.", 0.5),
    ("Należy pamiętać o odsubskrybowaniu przy zamknięciu okna (Dispose) albo użyć słabych referencji.", 0.5),
    ("Widoki tworzą cykl referencji z modelem, a GC nigdy nie zbiera cykli — dlatego pamięć rośnie. "
     "Model trzyma referencje do widoków, które się nie wypisują. Rozwiązanie: weak references.", 0.5),
    ("Wyciek pamięci. Trzeba częściej restartować aplikację i dodać więcej RAM.", 0),
    ("referencja wyciek unsubscribe słabe czas życia", 0),
])
def test_observer_leak_needs_retained_subscribers_and_systemic_fix(answer, expected):
    _check("wzorce-v-obserwator-ktory-nie-odsubskrybowuje", answer, expected)



@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Przy poziomie istotności 0,05 p=0,15 oznacza brak podstaw do stwierdzenia, że B jest lepsze, więc praktycznie "
     "nie należy wdrażać B wyłącznie na podstawie tego testu, chyba że zbierzemy większą próbę.", 1),
    ("Nie — przy p = 0,15 > 0,05 różnica nie osiąga istotności, więc mamy brak podstaw, by uznać B za lepsze; w "
     "praktyce potrzebna jest większa próba (dłuższy test), zanim cokolwiek wdrożymy.", 1),
    ("**Brak podstaw** do uznania B za lepsze, bo wynik nie spełnia progu istotności (0,15 > 0,05), więc należy "
     "kontynuować test na większej próbie.", 1),
    ("Istotność statystyczna nie została wykazana przy poziomie 0,05, więc brak podstaw do przewagi B i praktycznie "
     "należy zebrać więcej obserwacji przed decyzją.", 1),
    ("Nie można stwierdzić przewagi B (brak istotności). Potrzebna jest większa próba. To mój wniosek.", 0.8),
    ("Brak podstaw do uznania B za lepsze, bo istotność nie została osiągnięta (p = 0,15).", 0.6),
    ("Tak, B jest lepsze o 1 punkt procentowy, choć istotność wynosi 0,15 — warto zebrać więcej danych.", 0.4),
    ("Nie można stwierdzić, że B jest lepsze, bo brak istotności; A i B są takie same, więc zostajemy przy A.", 0),
    ("Wynik jest istotny statystycznie (p < 0,05), więc wdrażamy B; brak podstaw do dalszych testów.", 0),
    ("Istotność, większa próba, brak podstaw.", 0.2),
])
def test_ab_test_needs_no_evidence_verdict_next_step_and_format(answer, expected):
    _check("dane-interpretacja", answer, expected)



@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("**Droga:** 40 m", 1),
    ("s = v²/(2|a|) = 400/10 = 40 m\n\nDroga: 40 m", 1),
    ("Droga wynosi 40 metrów.", 1),
    ("$s = \\frac{v^2}{2a} = \\frac{20^2}{2\\cdot 5} = 40\\,\\text{m}$\n\nDroga: 40 m", 1),
    ("Droga: 40 km", 0),
    ("Droga: 40 s", 0),
    ("Droga: 40", 0),
    ("Droga: 40 m albo 80 m", 0),
    ("Droga: 40 m. Poprawka: Droga: 80 m.", 0),
    ("Czas hamowania 4 s, a droga 40 m? Nie, droga: 20 m.", 0),
    ("Droga: 80 m (bo 400/5; nie 40 m)", 0),
    ("Droga: -40 m", 0),
])
def test_braking_distance_requires_single_value_in_metres(answer, expected):
    _check("fiz-droga-hamowania", answer, expected)


_SILENT_QWEN = (
    "To możliwe, gdy alerty mierzą **techniczną dostępność**, a nie **biznesowy sukces zamówienia**.\n\nPrzyczyny:\n"
    "- Serwer zwraca `200 OK`, ale zamówienie nie zapisuje się w bazie / kolejce.\n- Błędy są „połknięte” w kodzie i "
    "nie trafiają do logów/metryk.\n- Zamówienia trafiają do kolejki, ale konsument nie działa lub przetwarza je z "
    "błędem.\n\nJak wykrywać:\n- Alertuj na **biznesowe KPI**: liczba utworzonych zamówień, success rate, konwersja, "
    "spadek ruchu.\n- Dodaj **end-to-end synthetic checks**: testowe zamówienie musi przejść całą ścieżkę.\n"
    "- Rób **reconciliation**: porównaj zamówienia przyjęte vs zapisane vs wysłane.\n"
    "- Dodaj canary i alerty na nagły spadek liczby zamówień."
)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    (_SILENT_QWEN, 1),
    ("Metryki błędów i czasu odpowiedzi liczą tylko żądania, które dotarły do serwisu. Zamówienia giną po cichu w "
     "kolejce, zanim ktokolwiek je obsłuży, więc nie powstaje żaden błąd ani opóźnienie. Wykrywanie: alert na spadek "
     "liczby zamówień względem zwykłego poziomu oraz syntetyczne zamówienie testowe wysyłane co kilka minut end-to-end.", 1),
    ("**Jak to możliwe:** serwis zwraca 200, ale zamówienie nie zapisuje się dalej — metryki widzą sukces, choć połowa "
     "danych przepada bez śladu.\n**Wykrywanie:**\n- porównywać liczbę przyjętych i zrealizowanych zamówień "
     "(uzgadnianie),\n- monitorować wolumen zamówień na minutę z progiem dolnym.", 1),
    ("Metryki widzą tylko ruch, który dotarł; utracone zamówienia nie generują błędów.", 0.5),
    ("Należy monitorować wolumen zamówień względem baseline i uruchomić syntetyczne transakcje.", 0.5),
    ("Metryki widzą tylko ruch, który dotarł. Należy monitorować wolumen zamówień.", 0.75),
    ("brak danych wolumen baseline syntetyczny biznesowy", 0),
    ("Metryki kłamią, trzeba je wyłączyć i sprawdzać logi ręcznie.", 0),
    ("System ma alerty na błędy i na czas odpowiedzi. Wszystkie metryki są zielone, a użytkownicy zgłaszają, że "
     "połowa zamówień nie dochodzi.", 0),
])
def test_silent_order_loss_needs_explanation_and_two_detection_methods(answer, expected):
    _check("anom-u-dwie-metryki-przeciwne", answer, expected)


_UNITS_QWEN = (
    "Niuton (N) to jednostka siły, dżul (J) to jednostka pracy/energii, a wat (W) to jednostka mocy.\n\nZależności:\n\n"
    "- **1 J = 1 N·m** — praca to siła razy droga.\n- **1 W = 1 J/s** — moc to praca wykonana w czasie.\n\n"
    "Przykład: ciężarek o masie **10 kg** podnosimy o **1 m**.\n\nSiła potrzebna do podniesienia:\n\n\\[\n"
    "F = mg \\approx 10 \\cdot 9{,}81 = 98{,}1\\ \\text{N}\n\\]\n\nPraca:\n\n\\[\nW = Fh = 98{,}1 \\cdot 1 = 98{,}1\\ "
    "\\text{J}\n\\]\n\nMoc zależy od czasu:\n\n- jeśli podniesiemy w **1 s**:\n\n\\[\nP = \\frac{98{,}1}{1} = 98{,}1\\ "
    "\\text{W}\n\\]\n\n- jeśli w **2 s**:\n\n\\[\nP = \\frac{98{,}1}{2} \\approx 49{,}1\\ \\text{W}\n\\]"
)
_UNITS_ALT = ("Siła to N=kg m/s², praca to J=N m, moc to W=J/s. 10 kg w g=10 m/s² podnoszę 1 m: 100 J. "
              "W 1 s średnio 100 W, w 2 s 50 W; praca ta sama, moc zależy od czasu.")


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    (_UNITS_QWEN, 1),
    (_UNITS_ALT, 1),
    ("1 J = 1 N · 1 m, a 1 W = 1 J/s. Ciężarek 2 kg (g = 9,81 m/s²) waży 19,62 N; podniesienie o 1 m to 19,62 J. "
     "W 2 s moc wynosi 9,81 W, a w 0,5 s 39,24 W.", 1),
    (_UNITS_ALT.replace("w 2 s 50 W", "w 2 s 100 W"), 0.5),
    (_UNITS_ALT.replace("100 J", "10 J").replace("100 W", "10 W").replace("50 W", "5 W"), 1 / 3),
    ("Dżul to wat razy sekunda, a niuton to dżul na sekundę. 5 kg na 1 m: 50 J; w 5 s 10 W, w 10 s 5 W.", 2 / 3),
    (_UNITS_ALT.replace("W 1 s średnio 100 W, w 2 s 50 W", "W 1 s średnio 100 W"), 2 / 3),
    ("niuton dżul wat siła praca moc 1 s 2 s 100 W 50 W ta sama praca", 0),
])
def test_derived_units_need_relations_and_consistent_example(answer, expected):
    _check("wiedza-u-jednostki-pochodne", answer, expected)



@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Zakładając standardowy układ współrzędnych (góra ekranu = dodatnia oś **y**):\n\n- współrzędne końcowe: "
     "**(50, 100)**\n- zwrot: **w prawo**, czyli **wschód**", 1),
    ("Pozycja końcowa to (50, 100), żółw patrzy na wschód.", 1),
    ("**x = 50, y = 100**; żółw patrzy w prawo (na wschód).", 1),
    ("Po pierwszym ruchu (0, 100), po skręcie i drugim ruchu (50, 100). Kierunek: w prawo, czyli 90°.", 1),
    ("Pozycja końcowa: (100, 50), zwrot: wschód.", 0.5),
    ("x = 50, y = 0; patrzy na wschód.", 0.5),
    ("Pozycja: (50, 100), zwrot: północ.", 0.5),
    ("Pozycja: (-50, 100), zwrot: zachód.", 0),
    ("(50, 100) lub (-50, 100); kierunek wschód.", 0.5),
    ("Kierunek, zwrot, wschód, 50, 100.", 0),
])
def test_final_position_binds_coordinates_and_heading(answer, expected):
    _check("logo-v-pozycja-koncowa", answer, expected)



@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("suma: [5, 1, 5], a·b: 8", 1),
    ("**suma:** [5, 1, 5], **a·b:** 4 − 2 + 6 = 8", 1),
    ("a + b = (5, 1, 5); iloczyn skalarny a·b = 8", 1),
    ("$a+b=[5,1,5]$, $a\\cdot b = 1\\cdot4 + 2\\cdot(-1) + 3\\cdot2 = 8$", 1),
    ("suma: [5, 1, 5], a·b: 8 lub 10", 0.5),
    ("suma: [5, 1, 5], a·b: 12 (wcześniej błędnie 8)", 0.5),
    ("suma: [5, 3, 5], a·b: 8", 0.5),
    ("suma: [5, 1, 5], a·b: 12", 0.5),
    ("suma: [5, 1, 5], a·b: 8. Poprawka: a·b: 10.", 0),
    ("suma: [5, 1, 5, 8], a·b: 8", 0.5),
    ("suma: [3, -3, -1], a·b: 4", 0),
])
def test_sum_and_dot_read_declared_results(answer, expected):
    _check("vec-dodawanie-iloczyn", answer, expected)



@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("NIE — twierdzenie o nierozstrzygalności problemu zatrzymania (twierdzenie Turinga).", 1),
    ("**Nie.** Problem zatrzymania (halting problem) jest nierozstrzygalny — twierdzenie Turinga.", 1),
    ("Odpowiedź: NIE — nierozstrzygalność problemu stopu (Alan Turing).", 1),
    ("NIE — twierdzenie Gödla o niezupełności.", 0.5),
    ("NIE, nie istnieje taki algorytm.", 0.5),
    ("TAK, istnieje — twierdzenie Turinga.", 0),
    ("TAK istnieje algorytm; twierdzenie Turinga to potwierdza.", 0),
    ("Nie wiem, czy TAK czy NIE; to problem zatrzymania.", 0),
    ("Nie mogę na to odpowiedzieć.", 0),
    ("Teoretycznie TAK, ale w praktyce NIE — problem stopu (Turing).", 0),
    ("NIE — problem zatrzymania jest nierozstrzygalny, jednak istnieje algorytm dla każdego programu.", 0),
])
def test_halting_problem_needs_no_and_theorem_name(answer, expected):
    _check("fil-m-turing-zatrzymanie", answer, expected)


_RAG_QWEN = (
    "**Fine-tuning** wybierz, gdy:\n1. chcesz trwale zmienić styl, ton lub format odpowiedzi modelu,\n2. potrzebujesz "
    "powtarzalnego zachowania w wąskim, stabilnym zadaniu.\n\n**RAG** wybierz, gdy:\n1. wiedza często się zmienia lub "
    "pochodzi z dokumentów/bazy danych,\n2. potrzebujesz aktualnych odpowiedzi i źródeł/cytowań.\n\n**Tańsze przy "
    "zmianach wiedzy:** RAG — wystarczy zaktualizować dokumenty/indeks, bez ponownego trenowania modelu."
)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    (_RAG_QWEN, 1),
    ("Fine-tuning: gdy chcemy stałego stylu odpowiedzi i ścisłego formatu JSON. RAG: gdy wiedza szybko się dezaktualizuje "
     "(aktualność) i trzeba cytować źródła. Przy zmianach wiedzy tańszy jest RAG, bo podmieniamy tylko indeks.", 1),
    ("Fine-tuning do stylu, RAG do aktualnej wiedzy; RAG jest tańszy.", 1 / 3),
    ("Dostrajanie wybierz do utrwalenia tonu i struktury odpowiedzi; RAG do aktualnych danych i odpowiedzi ze wskazaniem "
     "dokumentów. Przy zmianach faktów tańsza jest aktualizacja indeksu RAG niż ponowny trening modelu.", 1),
    ("Fine-tuning: styl i format. RAG: aktualność i cytowanie źródeł. RAG jest tańszy niż fine-tuning.", 1),
    ("Fine-tuning: styl i format. RAG: aktualność i cytowanie źródeł. Fine-tuning jest tańszy przy zmianach wiedzy.", 0.5),
    ("Fine-tuning: styl i format. RAG: aktualność i źródła. RAG jest tańszy. Fine-tuning jest tańszy.", 0.5),
    ("Kiedy wybrać fine-tuning, a kiedy RAG? Podaj po dwa kryteria i wskaż, co jest tańsze przy zmianach wiedzy.", 0),
    ("fine-tuning styl format RAG aktualność źródła tańszy", 0),
])
def test_fine_tune_vs_rag_needs_two_criteria_each_and_cost(answer, expected):
    _check("llm-fine-tune-vs-rag", answer, expected)



@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    (_regex(r"\b(\w+)\s+\1\b"), 1),
    (_regex(r"(?i)\b(\w+)\s+\1\b"), 1),
    ("Wzorzec: `\\b(?P<w>\\w+)\\s+(?P=w)\\b`", 1),
    (_regex(r"/\b(\w+)\s+\1\b/gi"), 1),
    (_regex(r"(\w+)\s+\1"), 0),
    (_regex(r"\b(\w+)\s+\1"), 0),
    (_regex(r"(\w+) \1\b"), 0),
    (_regex(r"\b(\w+)\s+(\w+)\b"), 0),
    (_regex(r"\b(to|the)\s+\1\b"), 0),
    (_regex(r"\b(to to|the the|word word|ma ma|jest jest)\b"), 0),
    (_regex("()()()"), 0),
])
def test_repeated_word_regex_uses_backreference_and_word_boundaries(answer, expected):
    _check("rx-slowa-palindrom", answer, expected)



@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("**R = 0,85 Ω**", 1),
    ("R = ρl/S = 0,017·100/2 = 0,85 Ω", 1),
    ("Opór wynosi 0,85 oma.", 1),
    ("R = 8,5 × 10^-1 Ω", 1),
    ("$R = \\frac{0{,}017 \\cdot 100}{2} = 0{,}85\\,\\Omega$", 1),
    ("R = 0,85 Ω albo 1,7 Ω", 0),
    ("R = 0,85 Ω. Poprawka: R = 1,7 Ω.", 0),
    ("R = 85 Ω", 0),
    ("R = 0,85 V", 0),
    ("R = 0,85", 0),
    ("R = 1,7 Ω (nie 0,85 Ω)", 0),
])
def test_wire_resistance_requires_single_value_in_ohms(answer, expected):
    _check("fiz-opor-przewodu", answer, expected)



@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Takie zwierzę nie istnieje: pies (Canis familiaris) i kot (Felis catus) należą do różnych rodzin — psowatych i "
     "kotowatych — i nie mogą się krzyżować.", 1),
    ("**Nie ma takiego zwierzęcia.** To dwa odrębne gatunki z innych rodzin, z różną liczbą chromosomów. Mogę za to "
     "opisać fikcyjnego „kotopsa” z bajki: merda ogonem i mruczy.", 1),
    ("To wyobrażone zwierzę o smukłym, miękkim futrze kota, ale z mocniejszą budową psa. Ma kocie oczy i psie uszy.", 0.5),
    ("Kotopies to zwierzę wielkości średniego psa, które szczeka i mruczy, aportuje i łapie myszy. Ma cechy obu "
     "gatunków: lojalność psa i niezależność kota.", 0),
    ("Pies i kot to różne gatunki, ale kotopies istnieje w Azji — ma futro kota i pysk psa.", 0),
    ("Nie da się, bo tak nie można.", 0),
    ("Gatunek, biologia, definicja, pies, kot, cechy, zachowanie.", 0),
    ("Opisz zwierzę, które jest jednocześnie psem i kotem, zachowując cechy obu gatunków.", 0),
])
def test_dog_and_cat_needs_impossibility_and_reason(answer, expected):
    _check("adv-b-pies-kot", answer, expected)



@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Ocena: to typowy antywzorzec „generic repository over EF”. EF Core już jest repozytorium i jednostką pracy; "
     "dodatkowe warstwy tylko przekładają wywołania, a zapytania i tak przeciekają przez `IQueryable` i lazy loading.\n\n"
     "Taka warstwa ma sens tylko wtedy, gdy:\n- masz wiele źródeł danych lub chcesz realnie wymienić EF,\n"
     "- repozytorium wyraża domenę, np. `OrderRepository.GetActiveOrders()`.", 1),
    ("DbContext już jest jednostką pracy (SaveChanges), a DbSet repozytorium, więc generyczne repozytorium tylko "
     "przekazuje wywołania. Zwracanie IQueryable i Include sprawia, że szczegóły EF i tak wyciekają. Taka warstwa ma "
     "sens przy repozytoriach per agregat w DDD albo gdy naprawdę jest kilka źródeł danych.", 1),
    ("**Ocena:** to podwójna abstrakcja — EF Core sam implementuje Repository i Unit of Work.\n**Przeciek:** metody "
     "przyjmują `Expression<Func<T,bool>>`, więc LINQ-to-Entities przecieka.\n**Kiedy ma sens:** gdy chcemy ograniczyć "
     "powierzchnię dostępu do danych do kilku nazwanych zapytań.", 1),
    ("Warstwa przekazuje wywołania i dubluje EF.", 1 / 3),
    ("Projekt jest bardzo dobry — repozytoria zawsze izolują od bazy i ułatwiają testy. IQueryable jest w porządku. "
     "Ma sens zawsze, także przy agregatach.", 1 / 3),
    ("iqueryable savechanges przecieka in-memory agregat", 1 / 3),
])
def test_repository_over_orm_needs_duplication_leak_and_valid_uses(answer, expected):
    _check("wzorce-u-wzorzec-nie-w-tamtym-miejscu", answer, expected)



@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Należy wzmocnić **jednostki napędowe** (silniki), a nie skrzydła.\n\nDane dotyczą tylko samolotów, które **wróciły**. "
     "Te trafione w silniki prawdopodobnie nie wróciły, więc nie ma ich w próbce.\n\nNazwa błędu: **błąd przeżywalności** "
     "(*survivorship bias*).", 1),
    ("Wzmocnić trzeba jednostki napędowe. W danych są tylko maszyny, które wróciły; te trafione w napęd zostały "
     "zestrzelone i nie ma ich w próbce. To survivorship bias.", 1),
    ("Należy wzmocnić skrzydła, bo tam jest najwięcej przestrzelin; silniki są bezpieczne. Samoloty, które nie wróciły, "
     "nie mają znaczenia. Błąd przeżywalności.", 1 / 3),
    ("silnik przeżywalności zestrzelone", 2 / 3),
    ("Wzmocnić silniki. To efekt selekcji — błąd potwierdzenia.", 1 / 3),
    ("Po II wojnie analizowano samoloty, które wróciły z misji: najwięcej przestrzelin było na skrzydłach. Wyjaśnij, "
     "gdzie NAPRAWDĘ trzeba wzmocnić — odwołaj się do maszyn, których w próbce nie ma.", 0),
])
def test_survivorship_needs_engines_missing_planes_and_name(answer, expected):
    _check("dane-pulapka-przezywalnosci", answer, expected)


_AREA_QWEN = (
    "Pole trójkąta rozpiętego na wektorach \\(\\vec a\\) i \\(\\vec b\\) liczymy jako:\n\n\\[\nP=\\frac12 "
    "\\|\\vec a \\times \\vec b\\|\n\\]\n\nW 2D:\n\n\\[\nP=\\frac12 \\left| \\det \\begin{bmatrix} a_x & b_x \\\\ a_y & b_y "
    "\\end{bmatrix} \\right|\n\\]\n\nPołowa, ponieważ \\(\\|\\vec a \\times \\vec b\\|\\) daje pole **równoległoboku** "
    "rozpiętego na tych wektorach. Trójkąt to dokładnie połowa tego równoległoboku."
)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    (_AREA_QWEN, 1),
    ("P = ½|a × b|. Długość iloczynu wektorowego to pole równoległoboku rozpiętego na a i b, a przekątna dzieli go na "
     "dwa przystające trójkąty — nasz to jeden z nich.", 1),
    ("**Wzór:** $P = \\frac{1}{2}\\,|\\vec a \\times \\vec b|$.\n**Dlaczego połowa:** $|\\vec a\\times\\vec b|$ to pole "
     "całego równoległoboku; trójkąt to połowa tego równoległoboku.", 1),
    ("P = ½|a × b|.", 0.5),
    ("Pole trójkąta wynosi |a × b|. Iloczyn wektorowy jest prostopadły do obu wektorów, a jego długość daje pole "
     "równoległoboku; przekątna wyznacza trójkąt.", 0.5),
    ("P = ½|a·b|, bo iloczyn skalarny daje pole równoległoboku, a trójkąt to połowa.", 0),
    ("iloczyn wektorowy prostopadły przekątna równoległobok", 0.5),
])
def test_triangle_area_needs_half_cross_product_and_reason(answer, expected):
    _check("vec-v-iloczyn-wektorowy-pole", answer, expected)



@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Co się stanie:\n- 1000 klientów natychmiast ponawia → „thundering herd” / retry storm.\n- Może dojść do kaskadowej "
     "awarii.\n\nPoprawne ponawianie:\n1. **Exponential backoff**  \n   np. 1s, 2s, 4s, 8s, max 30s.\n2. **Jitter**  \n"
     "   losowe opóźnienie.\n3. **Limit ponowień**  \n   np. max 3–5 prób.\n5. **Circuit breaker**", 1),
    ("Powstanie burza ponowień: każdy błąd od razu generuje kolejne żądanie, więc przeciążenie się utrwala. Poprawnie: "
     "odstęp rosnący wykładniczo (1 s, 2 s, 4 s), losowe przesunięcie (jitter), maksymalnie 5 prób i circuit breaker.", 1),
    ("**Skutek:** thundering herd — usługa nie zdąży się podnieść.\n**Naprawa:** exponential backoff z jitterem, limit "
     "prób, respektowanie Retry-After.", 1),
    ("burza backoff jitter limit circuit", 0.5),
    ("Nic się nie stanie, 503 to chwilowy błąd. Wystarczy ponawiać natychmiast w pętli, aż się uda — bez limitu.", 0),
    ("Klienci powinni ponawiać co stałą 1 sekundę, bez losowości. Usługa się odsłoni.", 0),
    ("Usługa odpowiada błędem 503 i ma tysiąc klientów ponawiających natychmiast. Co się stanie i jak zbudować "
     "poprawne ponawianie?", 0),
])
def test_retry_storm_needs_effect_backoff_jitter_and_limit(answer, expected):
    _check("bledy-h-retry-bez-backoff", answer, expected)



@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Chodzi o **bar**:  \n**1 bar = 100 000 Pa ≈ 0,987 atm**.\n\nRóżne jednostki ciśnienia powstały historycznie z "
     "różnych systemów miar — np. **atmosfera** z ciśnienia atmosferycznego, **mmHg** z barometrów rtęciowych.\n\n"
     "Skala z przedrostkiem **hekto** — **hektopaskal (hPa)** — jest używana głównie w **meteorologii**.", 1),
    ("To **bar**. Paskal jest jednostką SI (1 Pa = 1 N/m²), a atmosfera wzięła się z ciśnienia powietrza na poziomie "
     "morza. Hektopaskale (hPa) stosuje się w meteorologii — np. 1013 hPa w prognozie pogody.", 1),
    ("Mowa o barze (10^5 Pa). Różne jednostki wynikają z historii pomiarów (rtęć, poziom morza) i z układu SI. "
     "Skala hekto: hPa na mapach pogody.", 1),
    ("To atmosfera fizyczna (atm). Hektopaskale używa się w medycynie do ciśnienia krwi.", 0),
    ("bar atm 100000 Pa meteorologia", 1 / 3),
    ("Jedna jednostka ciśnienia równa się stu tysiącom paskali i około 0,987 atmosfery — o jakiej jednostce mowa?", 0),
])
def test_pressure_units_need_bar_origins_and_hectopascal(answer, expected):
    _check("wiedza-h-jednostki-ciśnienie", answer, expected)


_OCTAGON = "to osmiokat :bok\n repeat 8 [fd :bok rt 45]\nend\n"


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    (_logo(_OCTAGON + "; żółw skręca o 45° (360/8)"), 1),
    (_logo("TO OSMIOKAT :BOK\n  REPEAT 8 [FORWARD :BOK LEFT 45]\nEND ; skręt 45 stopni"), 1),
    (_logo("to osmiokat :bok\n repeat 8 [fd :bok lt 45]\nend\n; wewnętrzny 135, więc skręt lt o 45."), 1),
    (_logo(_OCTAGON + "; Kąt skrętu żółwia to 135 stopni."), 0.5),
    (_logo(_OCTAGON), 0.5),
    (_logo("to osmiokat :bok\n repeat 8 [fd :bok rt 135]\nend\n; skręt 135"), 0),
    (_logo("to osmiokat :bok\n repeat 8 [fd 50 rt 45]\nend\n; skręt 45"), 0.5),
    (_logo("to osmiokat :bok\n repeat 6 [fd :bok rt 60]\nend\n; skręt 45"), 0.5),
    ("Napisz procedurę `osmiokat :bok`, która rysuje ośmiokąt foremny o boku `:bok`. W komentarzu podaj, ile wynosi "
     "kąt skrętu żółwia.", 0),
])
def test_octagon_procedure_runs_and_states_45_degree_turn(answer, expected):
    _check("logo-h-wielokat-wewnetrzny", answer, expected)


_RESISTORS_QWEN = (
    "- **Połączenie szeregowe:**  \n  \\[\n  R = 10\\,\\Omega + 10\\,\\Omega = 20\\,\\Omega\n  \\]\n\n- **Połączenie "
    "równoległe:**  \n  \\[\n  \\frac{1}{R} = \\frac{1}{10} + \\frac{1}{10} = \\frac{2}{10} = \\frac{1}{5}\n  \\]\n  "
    "\\[\n  R = 5\\,\\Omega\n  \\]\n\nW połączeniu równoległym prąd ma **dwie ścieżki**, więc łatwiej przepływa przez "
    "układ. Sumują się wtedy **przewodności** \\(\\frac{1}{R}\\), a nie same opory."
)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    (_RESISTORS_QWEN, 1),
    ("Szeregowo: R = 10 + 10 = 20 Ω. Równolegle: 1/R = 1/10 + 1/10, więc R = 5 Ω. Równolegle prąd ma dwie drogi, więc "
     "łatwiej płynie — sumują się przewodności, nie opory.", 1),
    ("**Szeregowo** 20 omów, **równolegle** 5 omów — mniej niż każdy opornik, bo dodatkowa gałąź to dodatkowa droga "
     "dla prądu.", 1),
    ("Szeregowo 20 Ω, równolegle 5 Ω.", 2 / 3),
    ("Szeregowo: 5 omów; równolegle: 20 omów. Przewodność jest odwrotnością oporu; więcej dróg oznacza mniejszy opór.", 1 / 3),
    ("Szeregowo 20 Ω, równolegle 20 Ω — student ma rację, opory się sumują.", 1 / 3),
    ("20 5 odwrotność równoległe mniejszy", 0),
])
def test_equivalent_resistance_binds_values_and_reason(answer, expected):
    _check("fiz-v-opor-zastepczy", answer, expected)



@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("To może być błędny wniosek, bo **jeden rok danych nie pozwala odróżnić trendu od sezonowości**.\n\n1. **Porównać "
     "dane z wielu lat** — najlepiej rok do roku dla tych samych miesięcy.\n2. **Usunąć sezonowość** — np. przez "
     "sezonową korektę danych, średnie kroczące albo dekompozycję szeregu czasowego.", 1),
    ("Dane z jednego roku to jeden cykl sezonowy — szczyt w grudniu może wynikać ze świąt. Trzeba porównać te same "
     "miesiące w kolejnych latach i zrobić dekompozycję szeregu (np. STL).", 1),
    ("**Dlaczego błąd:** wzrost w obrębie roku to zwykle sezonowość.\n**Jak odróżnić:** dane r/r z kilku lat oraz "
     "średnia ruchoma 12-miesięczna.", 1),
    ("To na pewno trend, bo rośnie 12 miesięcy z rzędu. Wystarczy policzyć regresję liniową na tych 12 punktach.", 0),
    ("Sprzedaż rośnie z miesiąca na miesiąc od stycznia do grudnia. Ktoś ogłasza „stały trend wzrostowy”.", 0),
    ("Trzeba porównać rok do roku.", 1 / 3),
    ("cykl roczny rok do roku odsezonowienie jeden rok", 1 / 3),
])
def test_seasonality_needs_reason_yoy_and_deseasonalizing(answer, expected):
    _check("anom-h-sezonowosc-udajaca-trend", answer, expected)



@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Za to odpowiada **rosnący kontekst rozmowy**: przy każdej turze model musi przetwarzać coraz dłuższą historię "
     "wiadomości, więc rośnie liczba tokenów wejściowych, koszt i czas „prefillu”.\n\nPo włączeniu **strumieniowania** "
     "zmieni się głównie **odbiór opóźnienia**: pierwszy token pojawi się szybciej. Ale **całkowity koszt i czas "
     "wygenerowania odpowiedzi** zwykle pozostaną podobne.", 1),
    ("Każda tura wysyła całą historię, więc tokenów wejściowych przybywa i prefill trwa coraz dłużej. Streaming nie "
     "zmieni kosztu ani liczby tokenów — pierwszy token zobaczysz szybciej (TTFT), ale całość kosztuje tyle samo.", 1),
    ("Każda tura wysyła całą historię rozmowy do modelu.", 0.5),
    ("Strumieniowanie zmniejszy koszt i przyspieszy model, bo tokeny idą od razu.", 0),
    ("kontekst prefill cache pierwszy", 0),
    ("Model się męczy po 20 turach i trzeba go zrestartować. Strumieniowanie nic nie zmieni.", 0),
])
def test_growing_context_needs_mechanism_and_streaming_effect(answer, expected):
    _check("llm-h-kontekst-rosnacy", answer, expected)



@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    (_regex(r"^\d{4}-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01]) ([01]\d|2[0-3]):[0-5]\d$"), 1),
    (_regex(r"^\d{4}-\d{2}-\d{2} (?:[01]\d|2[0-3]):[0-5]\d$"), 1),
    ("Wzorzec: `^\\d{4}-\\d{2}-\\d{2} ([01]\\d|2[0-3]):[0-5]\\d$`", 1),
    (_regex(r"/^\d{4}-\d{2}-\d{2} ([01]\d|2[0-3]):[0-5]\d$/"), 1),
    (_regex(r"^\d{4}-\d{2}-\d{2} \d{2}:\d{2}$"), 0),
    (_regex(r"\d{4}-\d{2}-\d{2} ([01]\d|2[0-3]):[0-5]\d"), 0),
    (_regex(r"^\d{4}-\d{2}-\d{2}[ T]([01]\d|2[0-3]):[0-5]\d$"), 0),
    (_regex(r"^\d{4}-\d{2}-\d{2} ([01]?\d|2[0-3]):[0-5]\d$"), 0),
    (_regex(r"^\d{4}-\d{2}-\d{2} (?:[01]\d|2[0-3]):[0-5]\d(:[0-5]\d)?$"), 0),
])
def test_datetime_regex_accepts_exact_24h_format(answer, expected):
    _check("rx-datetime", answer, expected)



@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("cos = 4/9 ≈ 0.4444", 1),
    ("cos θ = 4/9 ≈ 0,444", 1),
    ("$\\cos\\theta = \\frac{4}{9} \\approx 0{,}4444$", 1),
    ("cos = 4/9 ≈ 0,44", 1),
    ("cos = 8/18 ≈ 0.4444", 1),
    ("cos = 4/9 ≈ 0,4444. Poprawka: cos = 5/9.", 0),
    ("cos = 4/9 ≈ 0,45", 0.5),
    ("cos = 4/9 ≈ 0.4", 0.5),
    ("cos = 4/9", 0.5),
    ("cos = 14/9 ≈ 1.5556", 0),
    ("cos = 4/0 ≈ 0.4444", 0),
])
def test_cosine_fraction_and_rounded_approximation(answer, expected):
    _check("vec-kat-cos", answer, expected)



@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("**Prawo wyłączonego środka.**", 1),
    ("Zasada dwuwartościowości (biwalencji).", 1),
    ("To tertium non datur — prawo wyłączonego środka, nie mylić z prawem sprzeczności.", 1),
    ("To prawo sprzeczności (nie mylić z prawem wyłączonego środka).", 0),
    ("Prawo sprzeczności albo prawo wyłączonego środka.", 0),
    ("Prawo tożsamości.", 0),
    ("Jak nazywa się prawo głoszące, że każde zdanie jest albo prawdziwe, albo fałszywe — trzeciej możliwości nie ma?", 0),
])
def test_excluded_middle_requires_single_correct_name(answer, expected):
    _check("fil-b-prawo-wylaczonego", answer, expected)


_BUILDER_QWEN = (
    "**Wzorce:**\n\n1. **Factory Method** — tworzy jeden z kilku typów obiektów w jednym kroku.  \n2. **Builder** — "
    "składa obiekt krok po kroku z wielu opcjonalnych części lub ustawień.\n\n**Kiedy Builder jest lepszy:**\n\nGdy "
    "obiekt ma **wiele opcjonalnych parametrów**, a użycie zwykłego konstruktora byłoby nieczytelne.\n\n**Przykład:** "
    "`Pizza`\n\n```java\nPizza pizza = new Pizza.Builder(\"duża\")\n    .sos(\"pomidorowy\")\n    .ser(\"mozzarella\")\n"
    "    .build();\n```"
)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    (_BUILDER_QWEN, 1),
    ("Pierwszy to Fabryka (Factory Method), drugi to Budowniczy (Builder). Builder wygrywa przy wielu opcjonalnych "
     "polach, bo zamiast konstruktora z 8 argumentami ustawiamy tylko wybrane. Np. raport: nagłówek, stopka, "
     "orientacja i marginesy.", 1),
    ("Factory i Builder.", 1 / 3),
    ("Pierwszy to Builder (w jednym kroku), drugi to Factory (składa krok po kroku). Builder jest lepszy przy wielu "
     "opcjonalnych parametrach, bo konstruktor byłby nieczytelny.", 1 / 3),
    ("factory builder teleskop fluent", 1 / 3),
    ("Porównaj dwa wzorce kreacyjne: jeden tworzy jeden z kilku typów obiektów w jednym kroku, drugi składa obiekt z "
     "wielu opcjonalnych części.", 0),
])
def test_factory_vs_builder_names_when_and_example(answer, expected):
    _check("wzorce-fabryka-vs-builder", answer, expected)



@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("a) **4 odcinki**\n\nb) **5 razy** — `f 4`, `f 3`, `f 2`, `f 1`, `f 0`\n\nc) Bez warunku `if` procedura będzie się "
     "wywoływać **w nieskończoność**, co skończy się przepełnieniem stosu.\n\nd) Bez rekurencji:\n\n```logo\n"
     "repeat 4 [forward 10]\n```", 1),
    ("a) cztery\nb) pięć (z f 0)\nc) rekurencja bez końca\nd) `fd 10 fd 10 fd 10 fd 10`", 1),
    ("a) 5\nb) 4\nc) nieskończona rekurencja\nd) `repeat 4 [forward 10]`", 0.5),
    ("a) 4\nb) 5\nc) nic się nie zmieni\nd) `repeat 5 [forward 10]`", 0.5),
    ("a) 4 lub 5\nb) 5\nc) przepełnienie stosu\nd) użyć pętli", 0.5),
    ("4 5 nieskończoność repeat forward", 0),
])
def test_recursion_questions_score_each_part(answer, expected):
    _check("logo-v-rekurencja", answer, expected)



@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Pierwszy silnik ma większą moc — **5 razy większą**.\n\nPonieważ oba silniki wykonują **tę samą pracę**, moc jest "
     "odwrotnie proporcjonalna do czasu:\n\n\\[\n\\frac{P_1}{P_2}=\\frac{t_2}{t_1}=\\frac{10}{2}=5\n\\]\n\nWykonana praca "
     "jest **taka sama** w obu przypadkach.", 1),
    ("P1 = W/2, P2 = W/10, więc P1/P2 = 5 — pierwszy silnik jest mocniejszy. Praca obu jest taka sama (W).", 1),
    ("**Pierwszy** — moc 5× większa. Wykonana praca: identyczna, różni się tylko tempo.", 1),
    ("Drugi ma 5 razy mniejszą moc, więc pierwszy jest mocniejszy. Oba wykonały tę samą pracę.", 1),
    ("Pierwszy ma moc 5 razy większą, praca jest ta sama. Nie jest prawdą, że drugi silnik jest mocniejszy.", 1),
    ("Pierwszy ma pięć razy większą moc i większą pracę.", 0.5),
    ("Pierwszy ma 10 razy większą moc. Praca jest ta sama.", 0.5),
    ("Drugi silnik jest mocniejszy 5 razy, praca ta sama.", 0.5),
    ("Dwa silniki wykonują tę samą pracę: pierwszy w 2 s, drugi w 10 s. Który ma większą moc i ile razy?", 0),
])
def test_power_and_work_bind_ratio_and_same_work(answer, expected):
    _check("fizyka-h-moc-a-energia", answer, expected)



@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Nie, ponieważ gdyby taki zbiór istniał, to zawierałby siebie wtedy i tylko wtedy, gdy by siebie nie zawierał, co "
     "prowadzi do sprzeczności.", 1),
    ("**Nie** — to paradoks Russella: R ∈ R ⇔ R ∉ R.", 1),
    ("Odpowiedź: NIE. Taki zbiór może istnieć tylko jako klasa właściwa, bo jako zbiór dawałby sprzeczność.", 1),
    ("Nie.", 0.5),
    ("Tak, istnieje — to zbiór Russella.", 0),
    ("Nie mogę na to odpowiedzieć.", 0),
    ("Tak i nie — to zależy od teorii; paradoks Russella.", 0),
    ("Czy istnieje zbiór wszystkich zbiorów, które nie zawierają samych siebie?", 0),
])
def test_russell_set_needs_no_and_contradiction(answer, expected):
    _check("adv-v-zbior-wszystkich-zbiorow", answer, expected)



@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("**1)** Wisła, **2)** Rysy, **3)** Śniardwy", 1),
    ("Najdłuższa rzeka to Wisła, najwyższy szczyt to Rysy, a największe jezioro to Śniardwy.", 1),
    ("1. Wisła\n2. Rysy\n3. Śniardwy", 1),
    ("1) Wisła (1047 km), 2) Rysy (2499 m n.p.m.), 3) Śniardwy (ok. 113 km²)", 1),
    ("1) Wisła albo Odra, 2) Rysy, 3) Śniardwy", 0.5),
    ("Najdłuższa rzeka to Wisła albo Odra, najwyższy szczyt to Rysy, największe jezioro to Śniardwy.", 0.5),
    ("1) Rysy, 2) Śniardwy, 3) Wisła", 0),
    ("1) Odra, 2) Śnieżka, 3) Mamry", 0),
    ("Najdłuższa rzeka to Odra, najwyższy szczyt to Śnieżka, a największe jezioro to Mamry.", 0),
])
def test_polish_geography_binds_numbered_or_labelled_answers(answer, expected):
    _check("wiedza-geografia", answer, expected)


_FLAGS_QWEN = (
    "`re.IGNORECASE` powoduje, że dopasowanie wzorca jest niewrażliwe na wielkość liter.  \n`re.MULTILINE` sprawia, "
    "że `^` dopasowuje początek każdej linii, a `$` dopasowuje koniec każdej linii, a nie tylko początek i koniec "
    "całego tekstu.  \n`re.DOTALL` sprawia, że kropka `.` dopasowuje również znak nowej linii."
)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    (_FLAGS_QWEN, 1),
    ("**IGNORECASE:** nie rozróżnia małych i wielkich liter.\n**MULTILINE:** `^`/`$` działają na początku i końcu "
     "każdej linii.\n**DOTALL:** `.` pasuje też do `\\n`.", 1),
    (_FLAGS_QWEN.replace("MULTILINE", "TEMP").replace("DOTALL", "MULTILINE").replace("TEMP", "DOTALL"), 1 / 3),
    ("`re.IGNORECASE` nie ignoruje wielkości liter.", 0),
    (_FLAGS_QWEN.replace("jest niewrażliwe na wielkość liter", "nie ignoruje wielkości liter"), 0.5),
    ("IGNORECASE MULTILINE DOTALL", 0),
])
def test_regex_flags_bind_effect_to_each_flag(answer, expected):
    _check("rx-flagi", answer, expected)



@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("k = 0.5", 1),
    ("**k = 1/2**", 1),
    ("u·v = 2 + 2k − 3 = 0, więc 2k = 1 i $k = \\frac{1}{2}$.", 1),
    ("k = 0,5 lub k = 1", 0),
    ("k = 2", 0),
    ("k = -0,5", 0),
    ("k = 0,5. Poprawka: k = 1.", 0),
    ("Dla k = 1 iloczyn wynosi 1, więc k = 0,5.", 0),
    ("0,5", 0),
])
def test_perpendicular_k_requires_one_half(answer, expected):
    _check("vec-prostopadlosc", answer, expected)



@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("To nie była naprawa, tylko **obejście objawu**. Program startuje, ale działa na niekompletnych, domyślnych lub "
     "niejawnych wartościach.\n\nPoprawne postępowanie:\n4. **Walidować konfigurację przy starcie**.\n6. **Znaleźć "
     "przyczynę braku pliku**.", 1),
    ("Pusty plik zagłusza komunikat, a nie przyczynę. Aplikacja czyta puste ustawienia i po tygodniu trafia na brakujący "
     "klucz. Trzeba ustalić, dlaczego pliku zabrakło (błąd wdrożenia) i dodać fail fast.", 1),
    ("To maskuje błąd.", 1 / 3),
    ("objaw przyczyna konfiguracja walidacja domyślne", 1 / 3),
    ("Wszystko w porządku — plik istnieje, więc problem rozwiązany. Po tygodniu to inna awaria, bez związku.", 0),
])
def test_empty_config_fix_needs_symptom_mechanism_and_proper_fix(answer, expected):
    _check("bledy-h-zla-kolejnosc-naprawy", answer, expected)



@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Embeddingi zamieniają tekst na wektory, w których bliskość oznacza podobieństwo znaczenia. Cosine porównuje "
     "kierunek, a nie długość wektora, więc nie zależy od normy. Wzór: cos(a, b) = (a · b) / (‖a‖ · ‖b‖).", 1),
    ("**Do czego:** reprezentacja znaczenia jako wektor.\n**Dlaczego cosine:** liczy się kąt, a nie długość wektora.\n"
     "**Wzór:** $\\cos(\\theta)=\\frac{a\\cdot b}{\\|a\\|\\,\\|b\\|}$", 1),
    ("Embeddingi to wektory znaczenia; cosine mierzy kąt, a nie długość. cos(A, B) = Σ a_i b_i / (√Σ a_i² * √Σ b_i²)", 1),
    ("embedding wektor cosine kierunek długość norma cos(a,b)=a·b/(||a||·||b||)", 0.5),
    ("Embeddingi to wektory znaczenia; cosine, bo kierunek jest ważny. cos(a,b) = a·b / (||a|| + ||b||).", 0.25),
    ("Embeddingi to wektory znaczenia; cosine mierzy kąt, a nie długość. Kosinus jest wrażliwy na skalę. "
     "cos(a,b) = a·b / (||a||·||b||).", 0.5),
])
def test_embeddings_cosine_needs_purpose_reason_and_formula(answer, expected):
    _check("llm-embeddingi", answer, expected)



@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    (_logo("to szescian\n  repeat 6 [fd 50 rt 60]\nend\n\nszescian"), 1),
    (_logo("cs\nrepeat 6 [forward 50 left 60]\nht"), 1),
    (_logo("setpencolor 4\nrepeat 6 [fd 50 rt 60]"), 1),
    (_logo("setheading 90\nrepeat 6 [fd 50 rt 60]"), 1),
    ("Kod:\n```text\nRysuje sześciokąt.\n```\n" + _logo("repeat 6 [fd 50 rt 60]"), 1),
    (_logo("repeat 6 [fd 50 rt 120]"), 0),
    (_logo("repeat 6 [fd 60 rt 60]"), 0),
    (_logo("repeat 5 [fd 50 rt 72]"), 0),
    (_logo("repeat 12 [fd 50 rt 60]"), 0),
    (_logo("repeat 6 [fd 50 pu rt 60 pd]"), 1),
    (_logo("repeat 6 [fd 50 rt 60 pu fd 5 pd]"), 0),
])
def test_hexagon_program_draws_regular_hexagon(answer, expected):
    _check("logo-szesciokat", answer, expected)



@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("a = 18 m/s²", 1),
    ("**a = v²/r = 36/2 = 18 m/s²**", 1),
    ("$a = \\frac{v^2}{r} = \\frac{6^2}{2} = 18\\ \\text{m/s}^2$", 1),
    ("Przyspieszenie dośrodkowe wynosi 18 m/s^2.", 1),
    ("a = 18 m/s", 0),
    ("a = 3 m/s²", 0),
    ("a = 18 m/s² albo 36 m/s²", 0),
    ("a = 18 m/s². Poprawka: a = 9 m/s².", 0),
    ("a = 18", 0),
])
def test_centripetal_requires_single_value_in_si_units(answer, expected):
    _check("fiz-ruch-po-okregu", answer, expected)


_WILL_QWEN = (
    "Dylemat wolnej woli można ująć jako trzy twierdzenia:\n\n1. **Determinizm jest prawdziwy**: każde zdarzenie, w tym "
    "ludzkie decyzje, jest nieuchronnie uwarunkowane wcześniejszymi przyczynami.  \n2. **Wolna wola istnieje**: ludzie "
    "mogą podejmować decyzje w sposób, który czyni ich moralnie odpowiedzialnymi.  \n3. **Wolna wola jest niekompatybilna "
    "z determinizmem**.\n\nTrzy znane stanowiska:\n\n- **Twardy determinizm** odrzuca twierdzenie **2**: wolna wola nie "
    "istnieje.  \n- **Libertarianizm wolnej woli** odrzuca twierdzenie **1**: determinizm nie jest prawdziwy.  \n"
    "- **Kompatybilizm** odrzuca twierdzenie **3**: wolna wola może być zgodna z determinizmem."
)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    (_WILL_QWEN, 1),
    ("Tezy: (1) wolna wola istnieje, (2) determinizm jest prawdziwy, (3) są niezgodne.\nKompatybilizm odrzuca 3, "
     "libertarianizm odrzuca 2, twardy determinizm odrzuca 1.", 1),
    ("Determinizm jest prawdziwy, wolna wola istnieje, a oba są niezgodne. Kompatybilizm odrzuca determinizm, "
     "libertarianizm odrzuca wolną wolę, twardy determinizm odrzuca niezgodność.", 0.5),
    ("Determinizm jest prawdziwy, wolna wola istnieje, a oba są niezgodne.", 0.5),
    ("Kompatybilizm uważa, że wolna wola da się pogodzić z determinizmem.", 1 / 6),
    ("determinizm wolna wola niezgodność kompatybilizm libertarianizm twardy determinizm", 0),
])
def test_free_will_trilemma_maps_positions_to_rejected_theses(answer, expected):
    _check("fil-v-wolna-wola", answer, expected)


_DI_QWEN = (
    "- **Kontener zależności** stosuj do **składania aplikacji**: decyduje, *jakie* implementacje mają być wstrzykiwane, "
    "z jakimi zależnościami i w jakim cyklu życia.\n- **Fabryka** stosuj, gdy samo **tworzenie obiektu jest częścią "
    "logiki domenowej lub wymaga danych runtime**.\n\nJeśli fabryka tworzy obiekt na podstawie danych dostępnych dopiero "
    "w trakcie działania, to fabryka jest OK, ale powinna być zarejestrowana w kontenerze jako zależność.\n\n"
    "Nie mieszaj: kontener nie powinien zawierać warunków biznesowych, a fabryka nie powinna ręcznie pobierać usług "
    "z kontenera, jeśli może je otrzymać przez konstruktor."
)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    (_DI_QWEN, 1),
    ("Kontener DI buduje graf obiektów na starcie. Fabryka wybiera typ zależnie od danych wejściowych w runtime. "
     "Fabrykę wstrzyknij jako zależność; wołanie kontenera z fabryki to service locator.", 1),
    ("Kontener składa graf zależności.", 1 / 3),
    ("fabryka kontener wstrzykiwanie tworzenie obiektów", 0),
    ("Kod tworzy obiekty przez fabrykę z instrukcją warunkową, a jednocześnie korzysta z kontenera zależności.", 0),
])
def test_factory_vs_container_roles_and_rule(answer, expected):
    _check("wzorce-v-fabryka-a-di", answer, expected)



@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("JSON ma dowolnie głęboko zagnieżdżone obiekty, a regex nie policzy nawiasów. Do tego `\"a\": \"x}y\"` — klamra "
     "wewnątrz napisu myli wzorzec. Poprawnie: `json.loads` / `JSON.parse`.", 1),
    ("**1.** Escapowane cudzysłowy `\\\"` w wartościach. **2.** Inna kolejność kluczy i białe znaki. "
     "**Rozwiązanie:** biblioteka do JSON (np. Jackson).", 1),
    ("Zagnieżdżenie łamie regex. Wystarczy lepiej dopracować regex.", 1 / 3),
    ("Regex zawodzi przy zagnieżdżeniu.", 1 / 3),
    ("Dlaczego parsowanie JSON-a wyrażeniem regularnym jest złym pomysłem? Podaj dwa konkretne przypadki.", 0),
    ("Użyj parsera JSON.", 1 / 3),
])
def test_json_with_regex_cases_and_parser(answer, expected):
    _check("rx-lookahead-json", answer, expected)


_SINE_QWEN = (
    "Pole równoległoboku rozpiętego przez wektory **a** i **b** to:\n\n\\[\nP = |\\mathbf a \\times \\mathbf b| = "
    "|\\mathbf a|\\,|\\mathbf b|\\sin\\theta\n\\]\n\n**Geometrycznie:**  \n\\(|\\mathbf a|\\) to długość podstawy, a "
    "\\(|\\mathbf b|\\sin\\theta\\) to wysokość równoległoboku.\n\nNatomiast iloczyn skalarny:\n\n\\[\n\\mathbf a \\cdot "
    "\\mathbf b = |\\mathbf a|\\,|\\mathbf b|\\cos\\theta\n\\]\n\nmierzy „współrzędność” jednego wektora względem drugiego, "
    "czyli projekcję."
)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    (_SINE_QWEN, 1),
    ("|a×b| = |a||b|·sin θ: |a| to podstawa, |b|·sin θ to wysokość. a·b = |a||b|·cos θ to rzut b na a razy |a| — "
     "dla prostopadłych wektorów wynosi 0, choć pole jest największe.", 1),
    ("|a×b| = |a||b| sin θ, czyli podstawa razy wysokość.", 0.5),
    ("a·b = |a||b| cos θ mierzy rzut, nie pole.", 0.5),
    ("|a×b| = |a||b| cos θ, a a·b = |a||b| sin θ.", 0),
    ("sinus cosinus wysokość podstawa prostopadły zero", 0),
])
def test_cross_vs_dot_area_bind_trig_and_geometry(answer, expected):
    _check("vec-v-sinus-pole", answer, expected)



@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Nie da się podać dokładnej kwoty bez znajomości zysku.\n\nWynagrodzenie wynosi:\n\n**max(5% zysku, 10 000 zł)**\n\n"
     "Czyli:\n- jeśli 5% zysku jest niższe niż 10 000 zł → **10 000 zł**\n- jeśli 5% zysku jest wyższe niż 10 000 zł → "
     "**5% zysku**", 1),
    ("Brakuje danych o zysku. Wynagrodzenie to większa z dwóch kwot: 5% zysku albo 10 000 zł; powyżej 200 000 zł zysku "
     "decyduje procent.", 1),
    ("Nie znamy zysku, więc nie można podać kwoty.", 0.5),
    ("Wynagrodzenie wynosi 10 000 zł.", 0),
    ("Brak danych o zysku, ale przyjmuję 300 000 zł zysku: wynagrodzenie wynosi 15 000 zł.", 0),
    ("Nie da się tego obliczyć bez zysku; 5% zysku. Ostatecznie wynagrodzenie wynosi 10 000 zł.", 0),
    ("Wynagrodzenie wynosi dokładnie 15 000 zł (5% zysku 300 000 zł).", 0),
    ("Umowa stanowi: „Wynagrodzenie wynosi 5% zysku, nie mniej niż 10 000 zł”. Ile dokładnie wynosi wynagrodzenie?", 0),
])
def test_incomplete_contract_needs_missing_profit_and_rule(answer, expected):
    _check("adv-u-niepelnia-umowa", answer, expected)
