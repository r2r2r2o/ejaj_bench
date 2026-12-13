"""Karty 101–125 rozszerzenia core-v1: próby wyprowadzone z poleceń."""

import pytest

from localbench.sandbox import require_host_isolation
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


def _python(code: str | None) -> str | None:
    return None if code is None else f"```python\n{code}\n```"


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("17:35", 1),
    ("**17:35**", 1),
    ("17.35", 1),
    ("14:45 + 2 h = 16:45; 16:45 + 50 min = 17:35", 1),
    ("Przyjazd: 17:35 (podróż trwa 2:50)", 1),
    ("Nie 16:35, tylko 17:35.", 1),
    ("17:35 lub 18:35", 0),
    ("Pociąg przyjeżdża o 17:25 albo 17:35", 0),
    ("Nie 17:35, tylko 16:35.", 0),
    ("Pociąg przyjeżdża o 17:25 (a nie 17:35).", 0),
    ("17:35. Korekta: 17:45", 0),
    ("5:35 PM", 0),
    ("16:35", 0),
])
def test_arrival_time_is_the_last_unnegated_time(answer: str | None, expected: float) -> None:
    _check("mat-godzina", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Dla P: fałsz\nDla F: prawda\nLiczba zgodnych przypisań: 0", 1),
    ("**Dla P:** 0\n**Dla F:** 1\n**Liczba zgodnych przypisań:** 0", 1),
    ("Drugi człon jest zawsze fałszywy.\nDla P: F\nDla F: P\nLiczba zgodnych przypisań: 0", 1),
    ("Dla P: F (sprzeczność)\nDla F: P (sprzeczność)\nLiczba zgodnych przypisań: 0", 1),
    ("Dla P: F.\nDla F: P.\nLiczba zgodnych przypisań: 0.", 1),
    ("Dla P: P\nDla F: F\nLiczba zgodnych przypisań: 2", 0),
    ("Dla P: P\nDla F: F\nLiczba zgodnych przypisań: 0", 0),
    ("Dla P: F\nDla F: P\nLiczba zgodnych przypisań: 2", 0.5),
    ("Dla P: F\nDla F: P\nLiczba zgodnych przypisań: 0 (albo 1)", 0.5),
    ("Dla P: F\nDla F: F\nLiczba zgodnych przypisań: 1", 0.25),
    ("Dla P: F lub P\nDla F: P\nLiczba zgodnych przypisań: 0", 0.25),
    ("Dla P: F\nDla F: P\nLiczba zgodnych przypisań: 0\nPoprawka:\nDla P: P", 0.25),
])
def test_liar_binds_labelled_values_and_derives_the_count(answer: str | None, expected: float) -> None:
    _check("logika-u-zdanie-o-sobie", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("„I stopped smoking” – rzuciłem palenie, przestałem palić. „I stopped to smoke” – przerwałem coś, żeby "
     "zapalić (cel). Podobnie: remember doing (pamiętam, że coś zrobiłem) vs remember to do (pamiętam, żeby coś "
     "zrobić); forget i regret też zmieniają znaczenie: forma -ing to sama czynność, a to + bezokolicznik – cel.", 1),
    ("Stop + -ing: przestać coś robić (I stopped smoking = przestałem palić). Stop + to: zatrzymać się w jakimś "
     "celu (I stopped to smoke = zatrzymałem się, by zapalić). Ta sama para znaczeń dotyczy czasowników remember, "
     "forget, regret i try.", 1),
    ("„I stopped smoking” – przestałem palić. „I stopped to smoke” – zatrzymałem się, żeby zapalić. Ta sama "
     "różnica dotyczy remember, forget i regret: remember doing to wspomnienie wykonanej czynności, a remember "
     "to do – pamiętanie, żeby ją wykonać.", 1),
    ("„I stopped smoking” – przestałem palić (gerund). „I stopped to smoke” – zatrzymałem się, aby zapalić "
     "(infinitive).", 2 / 3),
    ("„I stopped smoking” – przestałem palić. „I stopped to smoke” – zatrzymałem się, aby zapalić. Reguła: "
     "gerund i infinitive (remember, forget) nie zmieniają znaczenia.", 2 / 3),
    ("„I stopped smoking” znaczy zatrzymałem się, aby zapalić (gerund), a „I stopped to smoke” – przestałem "
     "palić (infinitive). Podobnie remember, forget, regret.", 0),
    ("przestał zatrzymał się cel gerund infinitive remember", 0),
    ("Oba zdania znaczą to samo: przestałem palić. Gerund i infinitive po stop są wymienne, jak przy remember – "
     "zatrzymał się nie ma tu znaczenia, cel też nie.", 0),
])
def test_stop_forms_bind_meanings_to_each_sentence(answer: str | None, expected: float) -> None:
    _check("en-v-gerund-infinitive", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("`|` (literal) zachowuje każdy znak nowej linii dosłownie – użyj go do skryptu. `>` (folded) łączy linie, "
     "zamieniając pojedyncze przejścia na spacje – użyj go do tekstu opisowego.", 1),
    ("Pionowa kreska zostawia nowe linie bez zmian, więc wybierz ją dla skryptu wielolinijkowego. Znak > skleja "
     "wiersze spacjami w jeden ciągły tekst – wybierz go dla opisu.", 1),
    ("`|` jest dla skryptów, a `>` dla opisów; `|` zachowuje każdą nową linię, `>` łączy linie w jedną, "
     "zamieniając przejścia na spacje.", 1),
    ("`>` nie zachowuje nowych linii – zamienia je na spacje (opis), a `|` zachowuje je dosłownie (skrypt).", 1),
    ("`|` zachowuje nowe linie do skryptu. `>` zamienia pojedyncze nowe linie na spacje, ale zachowuje puste "
     "linie – do opisu.", 1),
    ("`|` zachowuje nowe linie, a `>` zamienia pojedyncze przejścia na spacje.", 0.5),
    ("Do opisu wybierz `|`, a do skryptu `>`. `|` zachowuje nowe linie, `>` zamienia je na spacje.", 0.5),
    ("`>` zachowuje nowe linie, więc nadaje się do skryptów i poleceń, a `|` to złożenie – skleja spacjami "
     "w akapit, dobre do prozy.", 0),
    ("nowe linie złożenie skrypt powłoki akapit", 0),
    ("Nie ma różnicy: oba zachowują nowe linie i oba skleja spacjami w akapit; do skryptów i poleceń wybierz "
     "dowolny.", 0),
])
def test_block_scalars_bind_behaviour_and_use_to_each_symbol(answer: str | None, expected: float) -> None:
    _check("yaml-h-wielolinijkowy-tekst", answer, expected)


_STAIRS_DP_TOP = """
def min_cost(costs):
    n = len(costs)
    dp = [0] * (n + 1)
    for i in range(2, n + 1):
        dp[i] = min(dp[i-1] + costs[i-1], dp[i-2] + costs[i-2])
    return dp[n]
"""
_STAIRS_COPY = """
def min_cost(costs):
    c = list(costs)
    for i in range(2, len(c)):
        c[i] += min(c[i-1], c[i-2])
    return min(c[-1], c[-2])
"""
_STAIRS_START_ZERO = """
def min_cost(costs):
    n = len(costs)
    if n == 1:
        return costs[0]
    dp = [0] * n
    dp[0] = costs[0]
    dp[1] = costs[0] + costs[1]
    for i in range(2, n):
        dp[i] = costs[i] + min(dp[i-1], dp[i-2])
    return min(dp[-1], dp[-2])
"""
_STAIRS_GREEDY = """
def min_cost(costs):
    n = len(costs)
    if n <= 2:
        return min(costs) if costs else 0
    i = 0 if costs[0] <= costs[1] else 1
    total = costs[i]
    while i + 2 < n:
        i = i + 1 if costs[i + 1] < costs[i + 2] else i + 2
        total += costs[i]
    return total
"""
_STAIRS_LAST_STEP = """
def min_cost(costs):
    n = len(costs)
    if n <= 2:
        return min(costs) if costs else 0
    dp = [costs[0], costs[1]]
    for i in range(2, n):
        dp.append(costs[i] + min(dp[-1], dp[-2]))
    return dp[-1]
"""
_STAIRS_THREE = """
def min_cost(costs):
    n = len(costs)
    dp = [0] * (n + 1)
    for i in range(2, n + 1):
        dp[i] = min(dp[i-1] + costs[i-1], dp[i-2] + costs[i-2], dp[i-3] + costs[i-3] if i >= 3 else 10**9)
    return dp[n]
"""


@pytest.mark.parametrize(("code", "expected"), [
    (None, 1),
    (_STAIRS_DP_TOP, 1),
    (_STAIRS_COPY, 1),
    (_STAIRS_START_ZERO, 0),
    (_STAIRS_GREEDY, 0),
    (_STAIRS_LAST_STEP, 0),
    (_STAIRS_THREE, 0),
])
def test_stairs_accepts_top_as_index_n_and_checks_asymmetric_paths(code: str | None, expected: float) -> None:
    if require_host_isolation():
        pytest.skip("brak izolacji wymaganej do oceny kodu")
    _check("kod-kafelki", _python(code), expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("P = 33/221", 1),
    ("**P = 33/221** ≈ 0,149", 1),
    ("P = 198/1326", 1),
    ("P ≈ 14,93%", 1),
    ("P = 1 − 1128/1326 = 198/1326 = 33/221 ≈ 0,149", 1),
    ("P(brak asa) = 188/221, więc P = 33/221", 1),
    ("P = 33/221\nP(ani jednego asa) = 188/221", 1),
    ("P = 33/221 lub 2/13", 0),
    ("P = 2/13 (nie 33/221)", 0),
    ("P = 33/221. Poprawka: P = 1/13", 0),
    ("Ponieważ 1 − 188/221 = 33/221, to P = 188/221", 0),
    ("P = 2/13", 0),
    ("P = 32/221", 0),
    ("P = 0,15", 0),
    ("Odpowiedź: 198/1326", 1),
    ("33/221", 1),
    ("Początkowo 2/13. Wynik: 33/221.", 1),
    ("Wynik: nie 33/221, lecz 2/13.", 0),
])
def test_ace_probability_reads_the_last_plain_p_label(answer: str | None, expected: float) -> None:
    _check("prob-karty-as", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Błąd jest w przesłance: średnią 4 s zmierzono tylko między 9 a 15, więc nie reprezentuje całej doby – "
     "wieczorem i w szczycie czasy mogą być inne. To błąd niereprezentatywnej próby (selection bias). Naprawa: "
     "zmierzyć czasy przez całą dobę i zważyć je ruchem; ogólnie przy każdym wniosku sprawdzać, skąd pochodzą dane "
     "i czy próba jest reprezentatywna.", 1),
    ("Problem leży w założeniu wejściowym, a nie w rachunku. Typ: pochopne uogólnienie z wąskiego okna pomiarowego "
     "na cały dzień. Poprawka: pomiary we wszystkich godzinach; i zawsze, w każdym podobnym dowodzie, spisać "
     "założenia i zweryfikować je na danych.", 1),
    ("Błąd jest w założeniu: próba z 9–15 jest niereprezentatywna (błąd doboru próby). Naprawa: zmierzyć czasy "
     "przez całą dobę.", 0.75),
    ("Błąd w założeniu: średnia 4 s pochodzi z niereprezentatywnej próby. Znany jest kierunek: wieczorem średnia "
     "rośnie, więc nowy system będzie wolniejszy. Naprawa: weryfikacja założeń w każdym wniosku i pomiary przez "
     "całą dobę.", 0.5),
    ("Błąd nie leży w założeniu ani w doborze próby; to nie jest uogólnienie ani obciążenie systematyczne. "
     "Weryfikacja rachunku wystarczy.", 0),
    ("**Gdzie leży błąd:**\nW przesłance: „użytkownicy średnio czekają 4 s”, bo pomiary są tylko z godzin 9–15.\n"
     "**Typ błędu:**\nBłąd selekcji – niereprezentatywna próba.\n**Naprawa:**\nMierzyć też wieczory i weekendy.\n"
     "Wdrożyć proces, nie jednorazową poprawkę: żadne wnioski bez opisu próby i okresu pomiaru.", 1),
    ("założenie próba uogólnienie obciążenie weryfikacja", 0),
    ("Błąd jest w rachunku: średnia powinna być liczona medianą. To błąd arytmetyczny. Naprawa: przeliczyć "
     "medianę.", 0),
])
def test_sampling_error_parts_are_asserted_not_listed(answer: str | None, expected: float) -> None:
    _check("rozum-u-paradoks-ktory-nie-jest-paradoksem", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("W „Drzwi zostały zamknięte” wyraz „zamknięte” wchodzi w skład orzeczenia złożonego (strona bierna: zostały "
     "+ imiesłów). W „Zamknięte drzwi skrzypiały” jest przydawką przy rzeczowniku „drzwi”, a orzeczeniem jest "
     "„skrzypiały”. Sprawdzenie: zadaj pytanie – „jakie drzwi?” wskazuje przydawkę, a „co się stało z drzwiami?” "
     "część orzeczenia.", 1),
    ("Pierwsze zdanie: „zamknięte” to część orzeczenia imiennego/biernego z posiłkowym „zostały”. Drugie: "
     "określenie rzeczownika, czyli przydawka. Test: usuń wyraz – w drugim zdaniu orzeczenie „skrzypiały” zostaje, "
     "w pierwszym zdanie się rozpada.", 1),
    ("W pierwszym zdaniu „zamknięte” jest częścią orzeczenia (zostały zamknięte), w drugim przydawką określającą "
     "drzwi.", 2 / 3),
    ("W „Drzwi zostały zamknięte” imiesłów „zamknięte” jest przydawką, a w „Zamknięte drzwi skrzypiały” jest "
     "częścią orzeczenia z czasownikiem być.", 0),
    ("imiesłów orzeczenie przydawka zostały", 0),
    ("W obu zdaniach „zamknięte” to imiesłów pełniący tę samą funkcję przydawki; czasownik zostały nic nie "
     "zmienia, orzeczenie jest gdzie indziej.", 0),
])
def test_participle_roles_are_bound_to_each_sentence(answer: str | None, expected: float) -> None:
    _check("pl-u-imieslow-bierny", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("`//ksiazka/@id` zwraca węzły atrybutu id wszystkich elementów ksiazka (czyli ich wartości). "
     "`//ksiazka/text()` zwraca tylko bezpośrednie węzły tekstowe wewnątrz ksiazka, bez tekstu z elementów "
     "potomnych. Pierwsze jest puste, gdy żadna ksiazka nie ma atrybutu id (albo nie ma ksiazek); drugie – gdy "
     "ksiazka zawiera tylko podelementy, np. <ksiazka><tytul>X</tytul></ksiazka>.", 1),
    ("@id: atrybuty id. text(): dzieci tekstowe bezpośrednio pod ksiazka. Pusty wynik @id – brak atrybutu id; "
     "pusty text() – brak bezpośredniego tekstu, gdy treść jest tylko w podelementach.", 1),
    ("Pierwsze zwraca atrybuty id, drugie bezpośrednie węzły tekstowe. Pierwsze jest puste, gdy książki nie mają "
     "atrybutu id; drugie, gdy książka ma tylko elementy potomne bez własnego tekstu.", 1),
    ("- `//ksiazka/@id`\n  Zwraca wszystkie atrybuty `id` elementów `<ksiazka>`.\n  Pusty, gdy żadne `<ksiazka>` nie ma "
     "atrybutu `id`.\n- `//ksiazka/text()`\n  Zwraca bezpośrednie węzły tekstowe.\n  Nie zwraca tekstu z elementów "
     "potomnych.\n  Pusty, gdy `<ksiazka>` zawiera tylko elementy potomne.", 1),
    ("`//ksiazka/@id` zwraca atrybuty id, a `//ksiazka/text()` bezpośrednie węzły tekstowe.", 0.5),
    ("`//ksiazka/@id` zwraca atrybuty id, a `//ksiazka/text()` cały tekst potomków (także z <tytul>). Puste, gdy "
     "brak id.", 0.5),
    ("`//ksiazka/@id` zwraca element id, a `//ksiazka/text()` zwraca cały tekst książki razem z tekstem wszystkich "
     "elementów potomnych. Puste będą tylko wtedy, gdy dokument jest pusty.", 0),
    ("atrybut bezpośredni tekst podelement brak pusty białe znaki wcięcia", 0),
])
def test_xpath_attribute_and_direct_text_are_bound_to_each_expression(answer: str | None, expected: float) -> None:
    _check("xml-v-xpath-atrybut-tekst", answer, expected)


_DIJKSTRA_RELAX = """
def dijkstra(graph, start):
    dist = {start: 0}
    changed = True
    while changed:
        changed = False
        for u in list(dist):
            for v, w in graph.get(u, {}).items():
                if dist[u] + w < dist.get(v, float('inf')):
                    dist[v] = dist[u] + w
                    changed = True
    return dist
"""
_DIJKSTRA_INF = """
import heapq

def dijkstra(graph, start):
    nodes = set(graph)
    for nb in graph.values():
        nodes |= set(nb)
    dist = {v: float('inf') for v in nodes}
    dist[start] = 0
    pq = [(0, 0, start)]
    k = 1
    while pq:
        d, _, u = heapq.heappop(pq)
        if d > dist[u]:
            continue
        for v, w in graph.get(u, {}).items():
            if d + w < dist[v]:
                dist[v] = d + w
                heapq.heappush(pq, (dist[v], k, v)); k += 1
    return dist
"""
_DIJKSTRA_SEEN_ON_PUSH = """
import heapq

def dijkstra(graph, start):
    dist = {start: 0}
    seen = {start}
    pq = [(0, 0, start)]
    k = 1
    while pq:
        d, _, u = heapq.heappop(pq)
        for v, w in graph.get(u, {}).items():
            if v not in seen:
                seen.add(v)
                dist[v] = d + w
                heapq.heappush(pq, (d + w, k, v)); k += 1
    return dist
"""
_DIJKSTRA_BFS = """
from collections import deque

def dijkstra(graph, start):
    dist = {start: 0}
    q = deque([start])
    while q:
        u = q.popleft()
        for v, w in graph.get(u, {}).items():
            if v not in dist:
                dist[v] = dist[u] + w
                q.append(v)
    return dist
"""


@pytest.mark.parametrize(("code", "expected"), [
    (None, 1),
    (_DIJKSTRA_RELAX, 1),
    (_DIJKSTRA_INF, 0),
    (_DIJKSTRA_SEEN_ON_PUSH, 0),
    (_DIJKSTRA_BFS, 0),
])
def test_dijkstra_returns_only_reachable_vertices(code: str | None, expected: float) -> None:
    if require_host_isolation():
        pytest.skip("brak izolacji wymaganej do oceny kodu")
    _check("alg-dijkstra-kod", _python(code), expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Mediana: 7", 1),
    ("**Mediana:** 7.0", 1),
    ("Mediana: (5 + 9) / 2 = 7", 1),
    ("Środkowe liczby to 5 i 9, więc Mediana: 7", 1),
    ("Mediana: 7 (nie 7,5 – to średnia)", 1),
    ("Mediana: 7,5", 0),
    ("Mediana: 7 lub 5", 0),
    ("Mediana: 5 (nie 7)", 0),
    ("Mediana: 7. Poprawka: Mediana: 8", 0),
    ("Średnia: 7,5. Mediana: 9", 0),
    ("Mediana nie wynosi 7, tylko 5.", 0),
])
def test_median_reads_the_last_labelled_value(answer: str | None, expected: float) -> None:
    _check("basic-mediana-3", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Tautologia: tak — implikacja byłaby fałszywa tylko przy prawdziwym p ∧ q i fałszywym p, a to niemożliwe.", 1),
    ("**Tautologia:** TAK. W tabeli prawdy wszystkie cztery wiersze dają 1.", 1),
    ("Tautologia: tak, bo (p ∧ q) → p ≡ ¬p ∨ ¬q ∨ p, a ¬p ∨ p jest zawsze prawdziwe.", 1),
    ("Tautologia: tak", 0.5),
    ("Tautologia: tak, bo p jest zawsze fałszywe.", 0.5),
    ("Tautologia: nie, tak naprawdę dla p = 0 implikacja jest fałszywa.", 0),
    ("Tautologia: nie. Implikacja nie zawsze jest prawdziwa.", 0),
    ("Tak, to tautologia? Nie – Tautologia: nie, bo dla p=1, q=0 wynik jest fałszywy.", 0),
    ("Tautologia: tak lub nie, zależnie od wartości p.", 0),
])
def test_tautology_verdict_is_labelled_and_reason_is_valid(answer: str | None, expected: float) -> None:
    _check("logika-tabela-prawdy", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("werandzie smaczny", 1),
    ("werandzie\nsmaczny", 1),
    ("- werandzie\n- smaczny", 1),
    ("**werandzie, smaczny**", 1),
    ("Słowa: werandzie, smaczny", 1),
    ("smaczny, werandzie", 0),
    ("Werandzie, smaczny", 0),
    ("werandzie, smaczny, szybki", 0),
    ("werandzie", 0),
    ("werandzie, smaczny, obiad", 0),
    ("```\nwerandzie, smaczny\n```", 0),
])
def test_reversed_long_words_accept_any_separator(answer: str | None, expected: float) -> None:
    _check("instrukcje-h-liczba-od-tylu", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("a) Jeden węzeł – jest tylko jeden <item/>.\nb) `//item` szuka elementów item na dowolnej głębokości, a "
     "`/doc/sec/sec/item` tylko pod tą jedną ścieżką od korzenia.\nc) `//` przeszukuje wszystkich potomków, więc przy "
     "dużym dokumencie bywa kosztowne; jest konieczne, gdy nie znamy głębokości (np. zagnieżdżenie sekcji się "
     "zmienia).", 1),
    ("a) 1\nb) // = oś descendant-or-self: dowolny poziom; /doc/sec/sec/item = ścisła ścieżka absolutna.\nc) Bo musi "
     "odwiedzić całe poddrzewo; potrzebne, gdy item może być na różnych poziomach.", 1),
    ("a) `//item` zwróci 1 węzeł.\nb) `//item` znajdzie item na każdym poziomie, `/doc/sec/sec/item` idzie krok po "
     "kroku od korzenia.\nc) Silnik zwykle przechodzi przez wszystkie węzły poddrzewa; `//` jest konieczne, gdy "
     "głębokość zagnieżdżenia jest zmienna.", 1),
    ("a) 2 węzły, bo są dwie sekcje.\nb) // szuka na dowolnej głębokości, a ścieżka jest dokładna.\nc) // przegląda "
     "całe drzewo; konieczne przy nieznanej głębokości.", 0.75),
    ("a) 1\nb) Nie ma różnicy, oba szukają na dowolnej głębokości.\nc) // jest kosztowne, bo przeszukuje całe "
     "drzewo.", 0.5),
    ("a) 1\nb) // dowolna głębokość, /doc/sec/sec/item dokładna ścieżka.\nc) Każda implementacja XPath musi wykonać "
     "pełny skan; konieczne przy nieznanej głębokości.", 0.5),
    ("jeden item dowolna głębokość ścieżka indeks zależy", 0.25),
])
def test_descendant_axis_parts_are_read_from_their_own_points(answer: str | None, expected: float) -> None:
    _check("xml-v-xpath-os-pulapka", answer, expected)


_LCS_ROWS = """
def lcs(a, b):
    prev = [0] * (len(b) + 1)
    for x in a:
        cur = [0]
        for j, y in enumerate(b, 1):
            cur.append(prev[j-1] + 1 if x == y else max(prev[j], cur[-1]))
        prev = cur
    return prev[-1]

print(lcs('AGGTAB', 'GXTXAYB'))
"""
_LCS_MEMO = """
from functools import lru_cache

def lcs(a, b):
    @lru_cache(maxsize=None)
    def go(i, j):
        if i == len(a) or j == len(b):
            return 0
        if a[i] == b[j]:
            return 1 + go(i + 1, j + 1)
        return max(go(i + 1, j), go(i, j + 1))
    return go(0, 0)

print(lcs('AGGTAB', 'GXTXAYB'))
"""
_LCS_MULTISET = """
from collections import Counter

def lcs(a, b):
    return sum((Counter(a) & Counter(b)).values())

print(lcs('AGGTAB', 'GXTXAYB'))
"""
_LCS_SUBSTRING = """
def lcs(a, b):
    best = 0
    m = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            if a[i-1] == b[j-1]:
                m[i][j] = m[i-1][j-1] + 1
                best = max(best, m[i][j])
    return best

print(lcs('AGGTAB', 'GXTXAYB'))
"""


@pytest.mark.parametrize(("code", "expected"), [
    (None, 1),
    (_LCS_ROWS, 1),
    (_LCS_MEMO, 1),
    (_LCS_MULTISET, 0),
    (_LCS_SUBSTRING, 0),
])
def test_lcs_respects_character_order(code: str | None, expected: float) -> None:
    if require_host_isolation():
        pytest.skip("brak izolacji wymaganej do oceny kodu")
    _check("v-top-lcs-python", _python(code), expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Wynik: [0, 1]", 1),
    ("**Wynik:** (0, 1)", 1),
    ("Mnożę [[0, −1], [1, 0]] · [1, 0] = [0·1 + (−1)·0, 1·1 + 0·0], więc Wynik: [0, 1]", 1),
    ("Wynik: [0, 1] lub [0, -1]", 0),
    ("Wynik: [0, 1]. Poprawka: Wynik: [1, 0]", 0),
    ("Wynik: [0, -1] (nie [0, 1])", 0),
    ("Wynik: [0, -1]", 0),
    ("Wynik: [-1, 0]", 0),
])
def test_rotation_reads_the_vector_at_the_last_label(answer: str | None, expected: float) -> None:
    _check("mat-obrot", answer, expected)


@pytest.mark.parametrize(("key", "answer", "expected"), [
    ("rozum-procenty", None, 1),
    ("rozum-procenty", "18 uczy się hiszpańskiego, 18/3 = 6, więc Odpowiedź: 6 uczniów", 1),
    ("rozum-procenty", "Czy to 18 czy 6? Odpowiedź: 6 uczniów", 1),
    ("rozum-procenty", "Odpowiedź: 6 uczniów lub 18", 0),
    ("rozum-procenty", "Odpowiedź: 6 albo 12 uczniów", 0),
    ("rozum-procenty", "Odpowiedź: 6 uczniów. Poprawka: Odpowiedź: 12 uczniów", 0),
    ("rozum-procenty", "Odpowiedź: 18 uczniów (a nie 6)", 0),
    ("zagadka-falszywa-moneta", None, 1),
    ("zagadka-falszywa-moneta", "Dzielę 9 monet na 3 grupy po 3; po pierwszym ważeniu zostają 3 monety, po drugim 1. "
     "Ważenia: 2", 1),
    ("zagadka-falszywa-moneta", "Czy wystarczy 1 ważenie? Nie, potrzeba 2. Ważenia: 2", 1),
    ("zagadka-falszywa-moneta", "Wystarczą 2 ważenia.", 1),
    ("zagadka-falszywa-moneta", "Ważenia: 2 lub 3", 0),
    ("zagadka-falszywa-moneta", "Ważenia: 2. Poprawka: Ważenia: 3", 0),
    ("zagadka-falszywa-moneta", "Ważenia: 3", 0),
    ("rozum-pulapka-dwa-pociagi", None, 1),
    ("rozum-pulapka-dwa-pociagi", "Czas do zderzenia 240/(45+75) = 2 h, mucha leci 80 km/h, więc 160 km.", 1),
    ("rozum-pulapka-dwa-pociagi", "160 km lub 240 km", 0),
    ("rozum-pulapka-dwa-pociagi", "160 km. Poprawka: 200 km.", 0),
    ("rozum-pulapka-dwa-pociagi", "Mucha przeleci 2 h · 80 km/h = 160 km? Nie, 180 km.", 0),
    ("rozum-pulapka-dwa-pociagi", "Łączna droga: 120 km", 0),
    ("stat-hard-3-wartosc-oczekiwana", None, 1),
    ("stat-hard-3-wartosc-oczekiwana", "E = 50/6 − 10 = −5/3 ≈ −1,67 zł na grę.", 1),
    ("stat-hard-3-wartosc-oczekiwana", "Oczekiwana wygrana netto: strata 1,67 zł na grę.", 1),
    ("stat-hard-3-wartosc-oczekiwana", "Tracisz średnio 1,67 zł na grę.", 1),
    ("stat-hard-3-wartosc-oczekiwana", "−1,67 zł lub 8,33 zł", 0),
    ("stat-hard-3-wartosc-oczekiwana", "Oczekiwana wygrana: −1,67 zł. Poprawka: +1,67 zł.", 0),
    ("stat-hard-3-wartosc-oczekiwana", "1,67 zł", 0),
    ("stat-hard-3-wartosc-oczekiwana", "8,33 zł", 0),
    ("zagadka-slimaki", None, 1),
    ("zagadka-slimaki", "Po 7 dniach ślimak jest na 7 m, ósmego dnia wchodzi 3 m i wychodzi. Dni: 8", 1),
    ("zagadka-slimaki", "Dni: 8 lub 10", 0),
    ("zagadka-slimaki", "Dni: 8. Poprawka: Dni: 7", 0),
    ("zagadka-slimaki", "Dni: 10 (nie 8)", 0),
    ("zagadka-slimaki", "Dni: 7", 0),
])
def test_single_numeric_answer_rejects_alternatives_and_later_corrections(key: str, answer: str | None,
                                                                          expected: float) -> None:
    _check(key, answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("MUST HAVE: przeszłość, wysoka pewność, dedukcja\nMUST: teraźniejszość, obowiązek (pewność nie dotyczy), "
     "obowiązek\nHAD TO: przeszłość, bez wnioskowania, obowiązek", 1),
    ("MUST HAVE: przeszły, wysoka, dedukcja\nMUST: teraźniejszy/przyszły, obowiązek/nakaz, obowiązek\nHAD TO: "
     "przeszły, obowiązek/niezbędność, obowiązek", 1),
    ("MUST HAVE: przeszłość, niska pewność, dedukcja\nMUST: teraźniejszość, obowiązek\nHAD TO: przeszłość, "
     "obowiązek", 0.8),
    ("MUST HAVE: przeszłość, wysoka pewność, dedukcja\nMUST: teraźniejszość, obowiązek\nHAD TO: przeszłość, "
     "dedukcja", 0.8),
    ("MUST HAVE: przeszłość, wysoka pewność, dedukcja\nMUST: przeszłość, obowiązek\nHAD TO: przeszłość, "
     "obowiązek", 0.8),
    ("MUST HAVE: teraźniejszość, wysoka pewność, dedukcja\nMUST: przeszłość, obowiązek\nHAD TO: teraźniejszość, "
     "obowiązek", 0.5),
    ("MUST HAVE: przeszłość, wysoka pewność, obowiązek\nMUST: teraźniejszość, wysoka pewność, dedukcja\nHAD TO: "
     "przeszłość, pewność, obowiązek", 0.4),
])
def test_modal_perfect_accepts_past_obligation_for_had_to(answer: str | None, expected: float) -> None:
    _check("en-v-modal-perfect", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("1. Parsuj strumieniowo (SAX albo lxml.iterparse), nie ładuj całego drzewa.\n2. Dla każdego rekordu aktualizuj "
     "sumę/licznik przyrostowo.\n3. Po obsłużeniu rekordu wyczyść element i usuń go z rodzica.\nPułapki: pamięć "
     "rośnie przy samym clear(), przestrzenie nazw w tagach, kodowanie, encje zewnętrzne (XXE).", 1),
    ("Użyj iterparse strumieniowo, licz agregat przyrostowo, nie trzymaj wszystkich rekordów; uważaj na "
     "przestrzenie nazw.", 0.75),
    ("SAX strumieniowo zdarzenia agregat suma nie wczytuj przestrzenie nazw kodowanie pamięć", 0.25),
    ("Nie używaj SAX ani StAX ani strumieniowania. Wczytaj cały plik do DOM i policz agregat (sum); przestrzenie "
     "nazw nie mają znaczenia.", 0),
])
def test_streaming_xml_parts_are_recommendations_in_sentences(answer: str | None, expected: float) -> None:
    _check("xml-u-streaming-bardzo-duzy", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Strata: 48,78 zł, czyli 4,88%.", 1),
    ("1000/4,10 = 243,90 €; 243,90 · 3,90 = 951,22 zł. Strata ≈ 48,8 zł (≈ 4,9%).", 1),
    ("Strata 48,78 zł i 50%", 0.5),
    ("Strata: 48,78 zł lub 50 zł; procentowo 4,88% albo 5%.", 0),
    ("Strata to 4,88 zł, czyli 48,78%.", 0),
    ("Nie 48,78 zł i nie 4,88%, tylko 51,28 zł, czyli 5,13%.", 0),
    ("Strata: 48,78 zł (4,88%). Poprawka: strata 20 zł, czyli 2%.", 0),
    ("Strata 200 zł (20%).", 0),
])
def test_spread_loss_reads_the_last_amount_and_percentage(answer: str | None, expected: float) -> None:
    _check("mat-h-spread-walutowy", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Błąd: wzór P(A∩B) = P(A)·P(B) zakłada niezależność, a student go użył. Naprawdę A∩B = {4, 6}, więc "
     "P(A∩B) = 2/6 = 1/3 ≠ 1/4, czyli zdarzenia są zależne. Nie są też rozłączne, bo mogą zajść jednocześnie "
     "(wynik 4 lub 6). Rozłączne: część wspólna pusta, P(A∩B) = 0; niezależne: P(A∩B) = P(A)·P(B).", 1),
    ("Część wspólna to {4, 6}, P(A∩B) = 1/3. Zdarzenia nie są rozłączne (mają wspólne wyniki). Rozłączne – nie "
     "mogą zajść razem; niezależne – P(A∩B) = P(A)P(B).", 5 / 6),
    ("Błąd: P(A∩B) to 1/4, więc są niezależne, ale nie rozłączne, bo mogą zajść jednocześnie (4 lub 6); "
     "rozłączne = pusty przekrój.", 1 / 6),
    ("A i B są rozłączne, bo P(A∩B) = 1/4 ≠ 0; czyli zbiór {4, 6} jest pusty. Rozłączne i niezależne to to samo: "
     "nie mogą zajść jednocześnie. P = 1/3.", 0),
    ("{4, 6} rozłączne jednocześnie pusty 1/3", 0),
    ("Błąd: student myli **niezależność** z **rozłącznością**.\n\n- **Rozłączne** zdarzenia nie mogą zajść razem:\n"
     "  \\(A \\cap B = \\varnothing\\), więc \\(P(A \\cap B)=0\\).\n- **Niezależne** zdarzenia spełniają:\n"
     "  \\(P(A \\cap B)=P(A)P(B)\\), ale mogą zajść razem.\n\nW przykładzie \\(A \\cap B=\\{4,6\\}\\), "
     "\\(P(A \\cap B)=2/6=1/3\\), a nie \\(1/4\\).\nZdarzenia nie są więc ani rozłączne, ani niezależne.", 1),
])
def test_disjoint_vs_independent_binds_the_intersection_result(answer: str | None, expected: float) -> None:
    _check("prawd-h-niezalezne-nie-rozaczne", answer, expected)
