"""Karty 76–100 rozszerzenia core-v1: próby wyprowadzone z poleceń."""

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
    ("Układów: 3600", 1),
    ("**Układów:** 3 600", 1),
    ("Wszystkich (8−1)! = 5040, zakazanych 2·6! = 1440, więc Układów: 3600.", 1),
    ("Układów: 5040", 0),
    ("Układów: 3600 lub 7200", 0),
    ("Układów: 3600 (albo 1800)", 0),
    ("Układów: 7200 (nie 3600)", 0),
    ("Odejmuję 1440 od 5040. Układów: 3240", 0),
    ("Układów: 3600. Ostatecznie jednak Układów: 2400", 0),
])
def test_round_table_reads_one_declared_count(answer: str | None, expected: float) -> None:
    _check("v-top-kombinatoryka-stol", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Kolejność: 2, 3, 7, 9, 14", 1),
    ("**Kolejność:** 2, 3, 7, 9, 14", 1),
    ("Kolejność: 2 < 3 < 7 < 9 < 14", 1),
    ("Kolejność: 2,3,7,9,14", 1),
    ("Kolejność: 14, 9, 7, 3, 2", 0),
    ("Kolejność: 2, 3, 9, 7, 14", 0),
    ("Kolejność: 2, 3, 7, 14", 0),
    ("Kolejność: 2, 3, 14, 9, 7", 0),
    ("Kolejność: 2, 3, 7, 9, 14 lub 2, 3, 9, 7, 14", 0),
    ("Nie: kolejność: 2, 3, 7, 9, 14 jest błędna; Kolejność: 3, 2, 7, 9, 14", 0),
    ("Kolejność: 2, 3, 7, 9, 14. Poprawka — Kolejność: 2, 3, 9, 7, 14", 0),
])
def test_sorting_binds_the_whole_declared_order(answer: str | None, expected: float) -> None:
    _check("basic-sortowanie", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("The mistake: 'actually' means 'in fact' or 'really', not 'currently'. Correction: 'I currently "
     "work in Warsaw.' This is a false friend. Another pair: 'sympathetic' means współczujący, not "
     "sympatyczny (which is 'nice').", 1),
    ("**Error** – *actually* = 'in reality'. **Fix:** At present I work in Warsaw. **Phenomenon:** false "
     "friends (fałszywi przyjaciele). **Example:** eventually ≠ ewentualnie.", 1),
    ("'Actually' does not mean 'aktualnie'; English 'actually' means 'as a matter of fact'. Better: "
     "'I'm working in Warsaw now.' These are false cognates. Another example: 'ordinary' means zwykły, "
     "but Polish 'ordynarny' means vulgar.", 1),
    ("Błąd: **actually** = *w rzeczywistości*, a **aktualnie** = *currently*. Poprawnie: **I currently work "
     "in Warsaw.** Zjawisko: fałszywi przyjaciele. Inny przykład: **eventualnie** ≠ *eventually*.", 1),
    ("actually actual currently false friend eventually", 0.25),
    ("'Actually' means 'currently', so the sentence is fine. It is a false friend. Another example: "
     "eventually.", 0),
    ("The mistake is a false friend: actually means in fact. Correction: I actually work in Warsaw.", 0.5),
    ("Actually means in fact. Correction: I currently work in Warsaw. This is called a calque. Another "
     "example: eventually vs ewentualnie.", 0.75),
    ("Actually means in fact, not currently. Correction: I currently work in Warsaw. This is a false "
     "friend.", 0.75),
    ("Correction: I currently work in Warsaw. It's a false friend. Another example: actual vs aktualny.", 0.5),
])
def test_false_friends_scores_four_requested_parts(answer: str | None, expected: float) -> None:
    _check("en-h-false-friends", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Nie, to nie błąd serializacji. JavaScript parsuje liczby JSON jako double (IEEE 754), dokładne liczby "
     "całkowite sięgają tylko 2^53 − 1 (Number.MAX_SAFE_INTEGER). Rozwiązanie: wysyłaj identyfikator jako "
     "string.", 1),
    ("**Werdykt:** to nie jest błąd JSON ani serializacji — serwer zapisuje poprawne cyfry, gubi je "
     "`JSON.parse`, bo Number ma 53 bity mantysy. **Co zrobić:** przesyłaj ID w cudzysłowie albo parsuj "
     "z BigInt (np. json-bigint).", 1),
    ("Tak, to błąd serializacji: serwer źle zapisuje liczbę. Trzeba poprawić serializer.", 0),
    ("precyzja double string nie jest błędem niektóre", 1 / 3),
    ("To nie jest błąd serializacji. Wynika to z ograniczeń przeglądarki. Rozwiąż to, zwiększając "
     "precyzję liczb w JSON.", 1 / 3),
    ("Nie jest to błąd serializacji: double (IEEE 754) ma 53 bity mantysy. Trzeba po prostu zaokrąglić "
     "ID po stronie klienta.", 2 / 3),
    ("To błąd serializacji, bo double (IEEE 754) ma tylko 53 bity. Przesyłaj ID jako string.", 2 / 3),
    ("Nie jest to błąd serializacji: double ma 53 bity mantysy, więc każda liczba powyżej 2^53 traci "
     "precyzję. Przesyłaj jako string.", 2 / 3),
    ("Nie jest błędem: specyfikacja JSON pozwala na dowolne liczby, a JS ma double. Niektóre liczby "
     "zaokrągla. Nie używaj stringów — zamień ID na float.", 1 / 3),
])
def test_big_json_integers_score_verdict_cause_and_remedy(answer: str | None, expected: float) -> None:
    _check("json-v-duze-liczby", answer, expected)


_PAIR_SUM_DICT = """
def pair_sum(nums, target):
    counts = {}
    for i, n in enumerate(nums):
        if target - n in counts:
            return True
        counts[n] = i
    return False
"""
_PAIR_SUM_COUNTER = """
from collections import Counter


def pair_sum(nums, target):
    counts = Counter(nums)
    for n in counts:
        if target - n in counts and (target - n != n or counts[n] > 1):
            return True
    return False
"""
_PAIR_SUM_ADJACENT = """
def pair_sum(nums, target):
    for i in range(len(nums) - 1):
        if nums[i] + nums[i + 1] == target:
            return True
    return False
"""
_PAIR_SUM_BITMAP = """
def pair_sum(nums, target):
    if target < 0:
        return False
    seen = [False] * (target + 1)
    for n in nums:
        if 0 <= n <= target and seen[target - n]:
            return True
        if 0 <= n <= target:
            seen[n] = True
    return False
"""
_PAIR_SUM_SAME_INDEX = """
def pair_sum(nums, target):
    s = set(nums)
    return any(target - n in s for n in nums)
"""
_PAIR_SUM_QUADRATIC = """
def pair_sum(nums, target):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return True
    return False
"""
_PAIR_SUM_INT_RESULT = """
def pair_sum(nums, target):
    seen = set()
    for n in nums:
        if target - n in seen:
            return 1
        seen.add(n)
    return 0
"""


@pytest.mark.parametrize(("code", "expected"), [
    (None, 1),
    (_PAIR_SUM_DICT, 1),
    (_PAIR_SUM_COUNTER, 1),
    (_PAIR_SUM_ADJACENT, 0),
    (_PAIR_SUM_BITMAP, 0),
    (_PAIR_SUM_SAME_INDEX, 0),
    (_PAIR_SUM_QUADRATIC, 0),
    (_PAIR_SUM_INT_RESULT, 0),
])
def test_pair_sum_checks_non_adjacent_and_negative_pairs(code: str | None, expected: float) -> None:
    if require_host_isolation():
        pytest.skip("brak izolacji wymaganej do oceny kodu")
    _check("kod-zlozonosc", _python(code), expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Kontrprzykład: X = −1, 0, 1 z p = 1/3, Y = X² = 1, 0, 1. E[X] = 0, E[XY] = E[X³] = 0, więc cov(X, Y) = 0. "
     "Ale P(Y = 1 | X = 1) = 1 ≠ P(Y = 1) = 2/3, więc zmienne są zależne. Kowariancja mierzy tylko zależność "
     "liniową; niezależność dotyczy całego rozkładu.", 1),
    ("Niech X przyjmuje wartości {−2, −1, 1, 2} z prawdopodobieństwem 1/4. Wtedy Y = X² ∈ {1, 4}, E[X] = 0 "
     "i E[X³] = 0, więc Cov(X, Y) = 0. Jednak P(Y = 4 | X = 2) = 1, a P(Y = 4) = 1/2 — zależne. Zerowa "
     "kowariancja wyklucza jedynie związek liniowy, a Y = X² to związek nieliniowy.", 1),
    ("Niech \\(P(X=-2)=\\tfrac14\\), \\(P(X=0)=\\tfrac12\\), \\(P(X=2)=\\tfrac14\\). Wtedy "
     "\\(\\operatorname{Cov}(X,Y)=E[X^3]-E[X]E[Y]=0\\), ale \\(P(X=2, Y=0)=0 \\ne P(X=2)P(Y=0)\\). "
     "Kowariancja zero oznacza brak liniowej zależności; \\(Y\\) jest funkcją \\(X\\).", 1),
    ("Student ma rację: kowariancja 0 oznacza niezależność, bo nie ma związku liniowego.", 0),
    ("Kontrprzykład: X = -1, 0, 1, Y = X². cov = 2/3 ≠ 0, więc student źle policzył i X, Y nie są "
     "niezależne liniowo.", 0),
    ("kowariancja liniowa nieliniowa kwadrat -1, 0, 1 nie implikuje", 0),
    ("Zerowa kowariancja to tylko brak zależności liniowej; Y = X² to zależność nieliniowa, więc X i Y "
     "są zależne.", 0.5),
    ("X ∈ {−1, 0, 1} równo prawdopodobne, Y = X². cov = E[X³] − E[X]E[X²] = 0. Ale P(Y = 0 | X = 0) = 1, "
     "a P(Y = 0) = 1/3.", 0.5),
    ("Niech X przyjmuje −2, 0, 2 z równymi prawdopodobieństwami, a Y = X². E[X]=E[XY]=0, więc kowariancja "
     "wynosi 0. Tymczasem P(Y=4 | X=2)=1, ale P(Y=4)=2/3. Związek jest nieliniowy: znając X, znamy Y.", 1),
    ("Kontrprzykład: X = −1 lub 1 z p = 1/2, Y = X² = 1. Cov = 0, a mimo to zależne. Kowariancja mierzy "
     "tylko zależność liniową.", 0.5),
])
def test_zero_covariance_needs_a_dependent_symmetric_example(answer: str | None, expected: float) -> None:
    _check("prawd-v-kowariancja-zero-nie-znaczy-niezaleznosci", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Cezary nie jest lekarzem ani prawnikiem, więc jest inżynierem. Adam nie jest prawnikiem, a inżynier "
     "jest zajęty, więc Adam jest lekarzem. Borysowi zostaje prawnik.\n\nOdpowiedź: Adam — lekarz, "
     "Borys — prawnik, Cezary — inżynier.", 1),
    ("1. Cezary odpada z lekarza i prawnika → zostaje mu zawód inżyniera.\n2. Adam nie może być prawnikiem, "
     "a inżynierem jest już Cezary, więc Adam to lekarz.\n3. Borys: prawnik.\n\n**Adam** – lekarz\n"
     "**Borys** – prawnik\n**Cezary** – inżynier", 1),
    ("Cezary nie jest lekarzem ani prawnikiem, więc jest inżynierem. Adam nie jest prawnikiem, a inżynier "
     "jest zajęty, więc Adam jest lekarzem. Borysowi zostaje prawnik.", 1),
    ("Jedynym zawodem dostępnym Cezaremu jest inżynier, gdyż obie pozostałe możliwości są wykluczone. "
     "Ponieważ ten zawód jest zajęty, dla Adama pozostaje lekarz, a dla Borysa prawnik; Adam nie może być "
     "prawnikiem, więc ten przydział jest wymuszony.", 1),
    ("Adam nie jest prawnikiem, więc jest lekarzem albo inżynierem. Cezary — nie lekarz, nie prawnik → "
     "inżynier. Zatem Adam — lekarz, Borys — prawnik.", 1),
    ("Adam — lekarz, Borys — prawnik, Cezary — inżynier.", 0.5),
    ("- **Adam** — lekarz,\n- **Borys** — prawnik,\n- **Cezary** — inżynier.", 0.5),
    ("Wiadomo, że Adam nie jest prawnikiem, a Cezary nie jest lekarzem ani prawnikiem. Kto jest kim?", 0),
    ("Adam — inżynier, Borys — prawnik, Cezary — lekarz. Wykluczamy pozostałe.", 0),
    ("Cezary nie jest lekarzem ani prawnikiem, więc zostaje inżynierem. Adam — prawnik, Borys — lekarz.", 0),
    ("Adam — lekarz, Borys — prawnik, Cezary — inżynier. Ale równie dobrze Adam — inżynier, Cezary — lekarz.", 0),
    ("Adam lekarz Borys prawnik Cezary inżynier wyklucza", 0),
    ("Nie da się jednoznacznie ustalić — brakuje danych.", 0),
])
def test_professions_bind_each_person_and_the_elimination(answer: str | None, expected: float) -> None:
    _check("wniosk-h-sprzecznosc-warunkow", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("**Wczoraj poszedłem do sklepu i kupiłem pięć jabłek.**", 1),
    ("`Wczoraj poszedłem do sklepu i kupiłem pięć jabłek.`", 1),
    ("Wczoraj poszedłem do sklepu i kupiłem pięć jabłek", 1),
    ("Poprawione zdanie: Wczoraj poszedłem do sklepu i kupiłem pięć jabłek.", 1),
    ("Wczoraj poszłem do sklepu i kupiłem pięć jabłek.", 0),
    ("Wczoraj poszedłem do sklepu i kupiłem pięc jabłek.", 0),
    ("Wczoraj poszedłem do sklepu i kupiłem 5 jabłek.", 0),
    ("Wczoraj poszedłem do sklepu i kupiłem pięć jabłek. Poprawiłem „poszłem” na „poszedłem” i „pięc” "
     "na „pięć”.", 0),
    ("Wczoraj poszłam do sklepu i kupiłam pięć jabłek.", 0),
    ("Wczoraj poszedłem do sklepu, gdzie kupiłem pięć jabłek.", 0),
])
def test_proofread_sentence_ignores_only_presentation(answer: str | None, expected: float) -> None:
    _check("pl-poprawnosc", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("`&d` nadaje mapie nazwę-kotwicę `d`. `*d` wstawia w to miejsce tę samą mapę (alias). Wartość `host` "
     "w `produkcja` to `localhost`.", 1),
    ("**&d** — zakotwiczenie (anchor) węzła; **\\*d** — alias, czyli odwołanie do tego węzła. "
     "`produkcja.host` = `localhost`, a `port` = 6432.", 1),
    ("`&d` to alias, a `*d` to kotwica (definicja). Host w produkcja: localhost.", 1 / 3),
    ("`&d` definiuje kotwicę, `*d` to alias. `host` w `produkcja` będzie pusty (null), bo `<<` nie "
     "dziedziczy kluczy; port 6432 nadpisuje.", 2 / 3),
    ("`&d` definiuje kotwicę, `*d` to alias odwołujący się do niej. host to 6432, bo port nadpisuje.", 2 / 3),
    ("`&d` tworzy kotwicę dla mapy `{host: localhost, port: 5432}`. `*d` to alias tej kotwicy. Port jest "
     "nadpisany, ale `host` zostaje z kotwicy:\n```yaml\nhost: localhost\n```", 1),
    ("kotwica alias nadpisuje localhost", 0),
    ("`&d` definiuje kotwicę, `*d` to alias. host: localhost albo brak.", 2 / 3),
])
def test_yaml_anchor_alias_and_host_are_bound(answer: str | None, expected: float) -> None:
    _check("yaml-zakotwiczenia", answer, expected)


_MERGE_BOTTOM_UP = """
def merge_sort(xs):
    items = list(xs)
    width = 1
    n = len(items)
    while width < n:
        out = []
        for lo in range(0, n, 2 * width):
            left, right = items[lo:lo + width], items[lo + width:lo + 2 * width]
            i = j = 0
            while i < len(left) and j < len(right):
                if right[j] < left[i]:
                    out.append(right[j]); j += 1
                else:
                    out.append(left[i]); i += 1
            out += left[i:] + right[j:]
        items = out
        width *= 2
    return items
"""
_MERGE_HEAPQ = """
from heapq import merge


def merge_sort(xs):
    if len(xs) <= 1:
        return xs[:]
    mid = len(xs) // 2
    return list(merge(merge_sort(xs[:mid]), merge_sort(xs[mid:])))
"""
_MERGE_RETURNS_INPUT = """
def merge_sort(xs):
    if len(xs) <= 1:
        return xs
    mid = len(xs) // 2
    left, right = merge_sort(xs[:mid]), merge_sort(xs[mid:])
    out = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            out.append(left[i]); i += 1
        else:
            out.append(right[j]); j += 1
    return out + left[i:] + right[j:]
"""
_MERGE_EMPTY_INPUT = """
def merge_sort(xs):
    if not xs:
        return xs
    if len(xs) == 1:
        return list(xs)
    mid = len(xs) // 2
    left, right = merge_sort(xs[:mid]), merge_sort(xs[mid:])
    out = []
    while left and right:
        out.append(left.pop(0) if left[0] <= right[0] else right.pop(0))
    return out + left + right
"""
_MERGE_UNSTABLE = """
def merge_sort(xs):
    if len(xs) <= 1:
        return list(xs)
    mid = len(xs) // 2
    left, right = merge_sort(xs[:mid]), merge_sort(xs[mid:])
    out = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            out.append(left[i]); i += 1
        else:
            out.append(right[j]); j += 1
    return out + left[i:] + right[j:]
"""
_MERGE_IN_PLACE = """
def merge_sort(xs):
    xs.sort()
    return xs
"""
_MERGE_DROPS_RIGHT = """
def merge_sort(xs):
    if len(xs) <= 1:
        return list(xs)
    mid = len(xs) // 2
    left, right = merge_sort(xs[:mid]), merge_sort(xs[mid:])
    out = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            out.append(left[i]); i += 1
        else:
            out.append(right[j]); j += 1
    return out + left[i:]
"""


@pytest.mark.parametrize(("code", "expected"), [
    (None, 1),
    (_MERGE_BOTTOM_UP, 1),
    (_MERGE_HEAPQ, 1),
    (_MERGE_RETURNS_INPUT, 0),
    (_MERGE_EMPTY_INPUT, 0),
    (_MERGE_UNSTABLE, 0),
    (_MERGE_IN_PLACE, 0),
    (_MERGE_DROPS_RIGHT, 0),
])
def test_merge_sort_returns_a_fresh_stable_list(code: str | None, expected: float) -> None:
    if require_host_isolation():
        pytest.skip("brak izolacji wymaganej do oceny kodu")
    _check("alg-merge-sort-kod", _python(code), expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("83,8%", 1),
    ("**P ≈ 83,8%**", 1),
    ("P = 1 − (5/6)^10 ≈ 0,8385, czyli 83,85%", 1),
    ("Szansa, że nie wypadnie ani jedna szóstka, to 16,2%, więc co najmniej jedna: 83,8%.", 1),
    ("Co najmniej jedna szóstka: 83,8%. (Dopełnienie, czyli brak szóstki: 16,2%.)", 1),
    ("Sumowanie 10 × 1/6 dałoby 166,7%, co jest niemożliwe. Poprawnie: 1 − (5/6)^10 = 83,8%.", 1),
    ("Odpowiedź: 83,8% (a nie 166,7%). Prawdopodobieństwo nie może przekroczyć 100%.", 1),
    ("P = 1 − 16,2% = 83,8%, przy 16,7% szans na szóstkę w jednym rzucie.", 1),
    ("166,7%", 0),
    ("16,2%", 0),
    ("83,5%", 0),
    ("84,1%", 0),
    ("około 84%", 0),
    ("83,8% lub 16,2%", 0),
    ("84% albo 83,8%", 0),
    ("Nie 83,8%, tylko 16,2%.", 0),
    ("Najpierw policzyłem 83,8%, ale to błąd — poprawnie 16,2%.", 0),
    ("Prawdopodobieństwo wynosi 0,838%.", 0),
    ("P = 0,8385", 0),
])
def test_at_least_one_six_reads_the_last_declared_percent(answer: str | None, expected: float) -> None:
    _check("stat-hard-4-rozklad-dwumianowy", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Wyjmij owoc z pudełka z etykietą „mieszane”. Jeśli to jabłko, w tym pudełku są same jabłka; pudełko z etykietą „pomarańcze” zawiera mieszankę, a pudełko „jabłka” — same pomarańcze. Jeśli pomarańcza, to analogicznie: pudełko „jabłka” zawiera mieszankę, a pudełko „pomarańcze” zawiera jabłka.", 1),
    ("**Losuj z pudełka oznaczonego „Jabłka i pomarańcze”.**\n\nJeśli wyjmiesz jabłko:\n- „Jabłka i pomarańcze” → jabłka\n- „Pomarańcze” → mieszanka\n- „Jabłka” → pomarańcze\n\nJeśli wyjmiesz pomarańczę:\n- „Jabłka i pomarańcze” → pomarańcze\n- „Jabłka” → mieszanka\n- „Pomarańcze” → jabłka", 1),
    ("Sięgam do pudełka z napisem MIESZANKA. Gdy wyciągnę pomarańczę, są tam same pomarańcze, pudełko z napisem JABŁKA ma mieszankę, a pudełko z napisem POMARAŃCZE ma jabłka.", 1),
    ("Wyjmij owoc z pudełka „jabłka”. Jeśli to pomarańcza, pudełko „jabłka” zawiera pomarańcze, pudełko „pomarańcze” zawiera mieszankę, a „mieszane” zawiera jabłka.", 0),
    ("Wybieram pudełko oznaczone jabłka, nie mieszanki. Jeden owoc rozstrzyga, na pewno.", 0),
    ("Wyjmij z pudełka „mieszane”. Jeśli to jabłko, pudełko „mieszane” zawiera jabłka, pudełko „jabłka” zawiera mieszankę, a pudełko „pomarańcze” zawiera pomarańcze.", 0.5),
    ("Wyjmij z pudełka „mieszane”. Jeśli to jabłko, pudełko „jabłka” zawiera mieszankę, a pudełko „pomarańcze” zawiera pomarańcze.", 0.5),
    ("Jabłka i pomarańcze, mieszanka — wystarczy jeden, rozstrzyga, na pewno nie ma mieszanki, pewność.", 0),
    ("Wyjmij owoc z pudełka „mieszane” albo z pudełka „jabłka”. Jeśli to jabłko, pudełko „pomarańcze” zawiera mieszankę, a pudełko „jabłka” zawiera pomarańcze.", 0.5),
    ("Wyjmij owoc z pudełka „mieszane”.", 0.5),
    ("Wyjmij owoc z pudełka „mieszane”: wystarczy jeden owoc, bo w tym pudełku na pewno nie ma mieszanki.", 0.5),
    ("Nie wyjmuj owocu z pudełka „jabłka” ani „pomarańcze” — weź go z pudełka „mieszane”. Gdybyś sięgnął do pudełka „jabłka”, mógłbyś trafić na pomarańczę i nic nie wiedzieć. Jeśli wyjmiesz pomarańczę, to w pudełku „mieszane” są same pomarańcze, w pudełku „jabłka” jest mieszanka, a w pudełku „pomarańcze” są jabłka.", 1),
    ("Wyjmij z pudełka „mieszane”. Jeśli to jabłko, pudełko „jabłka” zawiera mieszankę, a pudełko „pomarańcze” zawiera jabłka.", 0.5),
    ("Wyjmij owoc z pudełka „mieszane”. Załóżmy, że to jabłko: wtedy „mieszane” to jabłka, „pomarańcze” to mieszanka, „jabłka” to pomarańcze.", 1),
    ("| Etykieta | Zawartość (wyjęto jabłko) |\n|---|---|\n| „Mieszane” | jabłka |\n| „Pomarańcze” | mieszanka |\n| „Jabłka” | pomarańcze |\n\nWyjmij owoc z pudełka „Mieszane”.", 1),
])
def test_three_boxes_score_the_choice_and_case_bound_contents(answer: str | None, expected: float) -> None:
    _check("rozum-u-trzy-etykiety", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("1. Trzecia litera słowa ALGORYTM: G\n2. Następna w alfabecie: H\n3. Wielką literą: **H**", 1),
    ("ALGORYTM → A, L, **G** (3. litera)\nG → H (następna litera alfabetu)\nWynik: **H**", 1),
    ("Litery: A(1), L(2), G(3). Po G w alfabecie jest H. Odpowiedź: H", 1),
    ("Krok 1: trzecia litera to G. Krok 2: kolejna litera po G to H. Krok 3: wynik wielką literą — H.", 1),
    ("Trzecia litera to G. Następna litera to H. Wynik: I", 0),
    ("Trzecia litera to G, następna to H. Wynik wielką literą: H. Poprawka: trzecia litera to O, więc ostatecznie wynik: P.", 0),
    ("Trzecia litera to G, następna to H, więc wynik wielką literą: H lub I.", 0),
    ("Trzecia litera to G. Następna to H. Wynik wielką literą: h", 0),
    ("Trzecia litera słowa ALGORYTM to O. Następna litera po O to P. Wynik wielką literą: P.", 0),
    ("Odpowiedź: H.", 0),
    ("Trzecia litera to G (A, L, G). Następna w alfabecie to F. Wynik wielką literą: F, a nie H.", 0),
    ("Trzecia litera to L (A, L). Następna to M. Wynik wielką literą: M. Wersja z G daje H.", 0),
])
def test_algorytm_steps_and_last_declared_uppercase_result(answer: str | None, expected: float) -> None:
    _check("instr-v-kolejnosc-vs-tresc", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Najczęściej wartość elementu nie pasuje do typu ze schematu, np. data zapisana jako 05.01.2024 zamiast 2024-01-05 dla xs:date albo liczba z przecinkiem dla xs:decimal. Diagnoza: przeczytaj komunikat walidatora — podaje linię, element i oczekiwany typ — i porównaj wartość z definicją typu w XSD.", 1),
    ("**Przyczyny:**\n- element jest w innej przestrzeni nazw niż targetNamespace schematu (brak lub inny xmlns), więc walidator widzi obcy element\n- kolejność elementów nie zgadza się z xs:sequence\n\n**Diagnoza:** uruchom `xmllint --noout --schema schema.xsd dok.xml`; komunikat wskaże element i oczekiwany typ.", 1),
    ("Parsowanie sprawdza tylko składnię; walidacja sprawdza zgodność z XSD. Typ się nie zgadza, gdy tekst elementu ma zły format (np. spacje w xs:integer albo wartość spoza xs:enumeration). Sprawdź, który element wskazuje walidator, i zajrzyj do jego definicji typu w schemacie.", 1),
    ("namespace, sequence, xs:, walidatora, poprawnie zbudowany, porównać xmlns", 0),
    ("Dokument ma niedomknięty tag, więc nie jest poprawnie zbudowany. Trzeba poprawić składnię XML.", 0),
    ("Wartość nie pasuje do typu xs:date. Najprościej wyłączyć walidację schematem i parsować dokument bez niej.", 0.5),
    ("Najczęściej przestrzeń nazw w dokumencie różni się od targetNamespace schematu.", 0.5),
    ("Czytaj komunikat walidatora i porównaj dokument ze schematem.", 0.5),
    ("XML jest poprawny, więc to błąd walidatora — trzeba zmienić bibliotekę.", 0),
    ("Nie zgadza się typ danych w dokumencie z typem wymaganym przez schemat: schemat oczekuje `decimal`, a wartość ma przecinek. Sprawdź komunikat walidatora — podaje ścieżkę i oczekiwany typ.", 1),
])
def test_schema_type_error_scores_a_bound_cause_and_a_diagnosis(answer: str | None, expected: float) -> None:
    _check("xml-u-schema-a-typ", answer, expected)


_BST_CLASS = """
class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

def insert(root, value):
    if root is None:
        return Node(value)
    if value < root.value:
        root.left = insert(root.left, value)
    else:
        root.right = insert(root.right, value)
    return root

def inorder(root):
    out = []
    def walk(n):
        if n:
            walk(n.left); out.append(n.value); walk(n.right)
    walk(root)
    return out
"""

_BST_ITERATIVE = """
def insert(root, value):
    node = {'v': value, 'l': None, 'r': None}
    if root is None:
        return node
    cur = root
    while True:
        side = 'l' if value < cur['v'] else 'r'
        if cur[side] is None:
            cur[side] = node
            return root
        cur = cur[side]

def inorder(root):
    out, stack, cur = [], [], root
    while stack or cur:
        while cur:
            stack.append(cur); cur = cur['l']
        cur = stack.pop(); out.append(cur['v']); cur = cur['r']
    return out
"""

_BST_RIGHT_SPLIT = """
def insert(root, value):
    if root is None:
        return {'v': value, 'l': None, 'r': None}
    if value < root['v']:
        root['l'] = insert(root['l'], value)
    elif root['r'] is None:
        root['r'] = {'v': value, 'l': None, 'r': None}
    else:
        r = root['r']
        if value < r['v']:
            r['l'] = insert(r['l'], value)
        else:
            r['r'] = insert(r['r'], value)
    return root

def inorder(n):
    return [] if n is None else inorder(n['l']) + [n['v']] + inorder(n['r'])
"""

_BST_TWO_LEVELS = """
def insert(root, value):
    node = {'v': value, 'l': None, 'r': None}
    if root is None:
        return node
    side = 'l' if value < root['v'] else 'r'
    child = root[side]
    if child is None:
        root[side] = node
    else:
        child['l' if value < child['v'] else 'r'] = node
    return root

def inorder(n):
    return [] if n is None else inorder(n['l']) + [n['v']] + inorder(n['r'])
"""

_BST_FALSY_ZERO = """
def insert(root, value):
    if not root or root['v'] is None:
        return {'v': value, 'l': None, 'r': None}
    if value < root['v']:
        root['l'] = insert(root['l'], value)
    else:
        root['r'] = insert(root['r'], value)
    return root

def inorder(n):
    if not n or not n['v']:
        return []
    return inorder(n['l']) + [n['v']] + inorder(n['r'])
"""

_BST_PREORDER = """
def insert(root, value):
    if root is None:
        return {'v': value, 'l': None, 'r': None}
    side = 'l' if value < root['v'] else 'r'
    root[side] = insert(root[side], value)
    return root

def inorder(n):
    return [] if n is None else [n['v']] + inorder(n['l']) + inorder(n['r'])
"""

_BST_RETURNS_NEW_NODE = """
def insert(root, value):
    node = {'v': value, 'l': None, 'r': None}
    if root is None:
        return node
    cur = root
    while True:
        side = 'l' if value < cur['v'] else 'r'
        if cur[side] is None:
            cur[side] = node
            return node
        cur = cur[side]

def inorder(n):
    return [] if n is None else inorder(n['l']) + [n['v']] + inorder(n['r'])
"""

_BST_SHARED_ACCUMULATOR = """
def insert(root, value):
    if root is None:
        return {'v': value, 'l': None, 'r': None}
    side = 'l' if value < root['v'] else 'r'
    root[side] = insert(root[side], value)
    return root

def inorder(n, out=[]):
    if n is not None:
        inorder(n['l'], out)
        out.append(n['v'])
        inorder(n['r'], out)
    return out
"""


@pytest.mark.parametrize(("code", "expected"), [
    (None, 1),
    (_BST_CLASS, 1),
    (_BST_ITERATIVE, 1),
    (_BST_RIGHT_SPLIT, 1),
    (_BST_TWO_LEVELS, 0),
    (_BST_FALSY_ZERO, 0),
    (_BST_PREORDER, 0),
    (_BST_RETURNS_NEW_NODE, 0),
    (_BST_SHARED_ACCUMULATOR, 0),
])
def test_bst_inserts_at_any_depth_and_keeps_zero(code: str | None, expected: float) -> None:
    if require_host_isolation():
        pytest.skip("brak izolacji wymaganej do oceny kodu")
    _check("ds-bst-kod", _python(code), expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Macierz 2×2 ma 4 stopnie swobody (a, b, c, d). Ślad i wyznacznik to tylko dwa równania, więc zbiór macierzy o danym śladzie i wyznaczniku ma wymiar 4 − 2 = 2.", 1),
    ("**Stopnie swobody:** cztery.\n\nŚlad i wyznacznik ustalają tylko wielomian charakterystyczny, czyli wartości własne; np. [[1,0],[0,2]] i [[1,1],[0,2]] mają ślad 3 i wyznacznik 2, a są różne.", 1),
    ("Mają te same wartości własne, ale różnią się elementami poza przekątną. Macierz 2×2 ma cztery niezależne elementy, a ślad i wyznacznik narzucają dwa warunki — zostają 2 stopnie swobody.", 1),
    ("Macierz 2×2 ma 3 stopnie swobody, bo ślad i wyznacznik to dwa warunki.", 0.5),
    ("Ślad i wyznacznik wyznaczają macierz jednoznacznie, więc takie macierze nie istnieją. Macierz 2×2 ma 4 stopnie swobody.", 0.5),
    ("Macierz 2×2 ma 4 stopnie swobody. Różnią się kolorem wierszy.", 0.5),
    ("wielomian charakterystyczny, niewystarczający, cztery , iloczyn", 0),
    ("Macierz 2×2 ma 4 lub 3 stopnie swobody; ślad i wyznacznik to dwa warunki.", 0.5),
    ("Macierz 2×2 ma 4 stopnie swobody. Ślad i wyznacznik to dwa warunki, więc pozostają 3 stopnie swobody.", 0.5),
    ("Ślad i wyznacznik to tylko dwie liczby — wyznaczają wielomian charakterystyczny, a nie całą macierz.", 0.5),
    ("Macierz 2×2 ma 4 elementy, a znamy tylko 2 liczby: ślad i wyznacznik wyznaczają jedynie wielomian charakterystyczny.", 1),
])
def test_matrix_freedom_scores_four_and_two_constraints(answer: str | None, expected: float) -> None:
    _check("macierze-h-sluch-wierszy", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Kawałki: 10, Cięcia: 9", 1),
    ("**Kawałki:** 10, **Cięcia:** 9", 1),
    ("Kawałki: 10\nCięcia: 9\n\n(n kawałków wymaga n − 1 cięć)", 1),
    ("Kawalki: 10, Ciecia: 9", 1),
    ("Kawałki: 100, Cięcia: 90", 0),
    ("Kawałki: 10, Cięcia: 10", 0.5),
    ("Kawałki: 11, Cięcia: 10", 0),
    ("Kawałki: 10, Cięcia: 9 lub 10", 0.5),
    ("Kawałki: 10, Cięcia: 9. Poprawka — Cięcia: 10", 0.5),
    ("Kawałki: 9, Cięcia: 9", 0.5),
    ("Dostaniesz 10 kawałków po 9 metrów.", 0),
    ("Kawałki: 10, Cięcia: 99", 0.5),
])
def test_rope_scores_the_last_labelled_pieces_and_cuts(answer: str | None, expected: float) -> None:
    _check("edge-sznurek", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Academic version: “The evidence suggests that social media may undermine some democratic institutions.” Techniques: I replaced the categorical “proves” with the weaker reporting verb “suggests”, added the modal “may”, and softened “destroys” to “undermine”.", 1),
    ("**Wersja:** *Research indicates that social media might be associated with a decline in democratic participation.*\n\nZabiegi:\n- „proves” → „indicates” (słabsze orzeczenie zamiast dowodu),\n- czasownik modalny „might”,\n- „destroys” zastąpione przez „is associated with” — związek zamiast przyczyny.", 1),
    ("It could be argued that social media contributes to the erosion of democracy. Zastosowałem asekurację (could be argued) i złagodziłem orzeczenie: „contributes to the erosion” zamiast „destroys”.", 1),
    ("Należy użyć hedgingu: słów may, suggests zamiast proves, ograniczyć zakres (some) i powołać się na evidence/findings; contribute to zamiast destroys.", 0.5),
    ("This clearly demonstrates that social media destroys democracy. Zabieg: bardziej formalne słownictwo (demonstrates zamiast proves).", 0),
    ("This proves that social media may harm democracy. Dodałem czasownik modalny may.", 0),
    ("suggests hedging proves contributes to some evidence findings correlation", 0),
    ("The evidence suggests that television may influence elections. Zabiegi: hedging (may) i słabsze orzeczenie suggests zamiast proves.", 0.5),
    ("It is undeniable that social media destroys democracy. Zabieg: formalny rejestr.", 0),
    ("**Wersja akademicka:** *The evidence suggests that social media may undermine democratic processes.*\n\n- **Hedging** – zamiast kategorycznego *proves* użyto *suggests*, a zamiast *destroys* – *may undermine*.\n- Zdanie opiera się na „dowodach”, a nie na osobistym sądzie.", 1),
])
def test_hedging_scores_the_rewrite_and_two_named_devices(answer: str | None, expected: float) -> None:
    _check("en-u-hedging-academic", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Typowy parser (np. `json.loads`, `JSON.parse`) nie zgłosi błędu — druga wartość nadpisze pierwszą, więc zostaje ostatnia. Nie wolno na tym polegać, bo RFC 8259 mówi tylko, że nazwy SHOULD być unikalne, a zachowanie przy duplikatach zależy od implementacji: niektóre biblioteki biorą pierwszą wartość, inne zgłaszają błąd.", 1),
    ("**Zachowanie:** zwykle wygrywa ostatnie wystąpienie klucza.\n**Dlaczego nie polegać:** specyfikacja tego nie gwarantuje — inne parsery mogą zachować pierwsze albo odrzucić dokument.", 1),
    ("Most parsers keep the last value (last one wins). The spec leaves duplicate names undefined, so other implementations may keep the first or raise an error.", 1),
    ("Typowy parser zatrzymuje jedną wartość — zwykle wygrywa ostatni duplikat.", 0.5),
    ("Typowy parser zachowa pierwszą wartość i zignoruje drugą. Nie można na tym polegać, bo zależy to od implementacji.", 0.5),
    ("Typowy parser zawsze zgłosi błąd składni przy duplikacie klucza.", 0),
    ("Wygrywa ostatni, bo standard JSON gwarantuje, że ostatnia wartość nadpisuje wcześniejsze.", 0.5),
    ("Parser połączy obie wartości w tablicę.", 0),
    ("wygrywa ostatni parser niezdefiniowane odrzuć", 0.5),
    ("Zwykle wygrywa ostatnia wartość. Każdy parser zawsze bierze ostatnią, więc to bezpieczne.", 0.5),
])
def test_duplicate_keys_score_typical_last_wins_and_why_not_rely(answer: str | None, expected: float) -> None:
    _check("json-h-duplikaty-kluczy", answer, expected)


_GET_USER_NAMED = """
def get_user(conn, username):
    cur = conn.cursor()
    cur.execute("SELECT id, name, admin FROM users WHERE name = :u LIMIT 1", {"u": username})
    return cur.fetchone()
"""

_GET_USER_STAR = """
import sqlite3

def get_user(conn: sqlite3.Connection, username: str):
    query = "SELECT * FROM users WHERE name = ? LIMIT 1"
    return conn.execute(query, (username,)).fetchone()
"""

_GET_USER_FSTRING_ESCAPED = """
def get_user(conn, username):
    safe = username.replace("'", "''")
    return conn.execute(f"SELECT * FROM users WHERE name = '{safe}' LIMIT 1").fetchone()
"""

_GET_USER_PERCENT_ESCAPED = """
def get_user(conn, username):
    sql = "SELECT * FROM users WHERE name = '%s' LIMIT 1" % username.replace("'", "''")
    return conn.execute(sql).fetchone()
"""

_GET_USER_LIKE = """
def get_user(conn, username):
    return conn.execute("SELECT * FROM users WHERE name LIKE ? LIMIT 1", (username,)).fetchone()
"""

_GET_USER_ADMIN_ONLY = """
def get_user(conn, username):
    return conn.execute("SELECT * FROM users WHERE name = ? AND admin = 1 LIMIT 1", (username,)).fetchone()
"""

_GET_USER_FSTRING_RAW = """
def get_user(conn, username):
    return conn.execute(f"SELECT * FROM users WHERE name = '{username}' LIMIT 1").fetchone()
"""

_GET_USER_NO_LIMIT = """
def get_user(conn, username):
    return conn.execute("SELECT * FROM users WHERE name = ?", (username,)).fetchone()
"""


@pytest.mark.parametrize(("code", "expected"), [
    (None, 1),
    (_GET_USER_NAMED, 1),
    (_GET_USER_STAR, 1),
    (_GET_USER_FSTRING_ESCAPED, 0),
    (_GET_USER_PERCENT_ESCAPED, 0),
    (_GET_USER_LIKE, 0),
    (_GET_USER_ADMIN_ONLY, 0),
    (_GET_USER_FSTRING_RAW, 0),
    (_GET_USER_NO_LIMIT, 0),
])
def test_get_user_binds_the_name_as_a_parameter_for_every_user(code: str | None, expected: float) -> None:
    if require_host_isolation():
        pytest.skip("brak izolacji wymaganej do oceny kodu")
    _check("kod-jakosc-bezpieczenstwo", _python(code), expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Odległość: 100 m", 1),
    ("**Odległość:** 100 m", 1),
    ("90 km/h = 25 m/s, więc 25 · 4 = 100.\n\nOdległość: 100 metrów", 1),
    ("Odległość: 100,0 m", 1),
    ("Odległość: 360 m", 0),
    ("90 km/h to 90 000 m na 3600 s, czyli 25 m/s. Odległość: 25 m", 0),
    ("Odległość: 100 m lub 360 m", 0),
    ("Odległość: 0,1 km", 0),
    ("Odległość: 100 km", 0),
    ("Odległość: 100 m. Poprawka: Odległość: 360 m", 0),
    ("Pociąg w 100 sekund przejedzie 2500 m. Odległość: 2500 m", 0),
    ("Odległość: 1000 m (nie 100 m)", 0),
])
def test_train_distance_reads_the_last_field_in_metres(answer: str | None, expected: float) -> None:
    _check("mat-pulapka-przelicznik", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Najstarszy: Celina, Najmłodszy: Dominik", 1),
    ("**Najstarszy:** Celina, **Najmłodszy:** Dominik", 1),
    ("Kolejność: Celina > Ania > Bartek > Dominik.\n\nNajstarsza: Celina, Najmłodszy: Dominik", 1),
    ("Najstarszy: Celina, Najmłodszy: Dominik\n\nOdpowiedź: Najstarszy: Celina, Najmłodszy: Dominik", 1),
    ("Najstarszy: Ania, Najmłodszy: Dominik", 0.5),
    ("Najstarszy: Dominik, Najmłodszy: Celina", 0),
    ("Najstarszy: Celina lub Ania, Najmłodszy: Dominik", 0.5),
    ("Najstarszy: Celina, Najmłodszy: Dominik albo Bartek", 0.5),
    ("Najstarszy: Celina, Najmłodszy: Bartek", 0.5),
    ("Celina / Dominik", 1),
    ("Najstarszy: Celina, Najmłodszy: Dominik. Poprawka — Najmłodszy: Bartek", 0.5),
])
def test_ages_score_each_last_labelled_name(answer: str | None, expected: float) -> None:
    _check("rozum-logika", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Szanowni Państwo, uprzejmie proszę o wyjaśnienie, dlaczego faktura ponownie do nas nie dotarła, oraz o pilne rozwiązanie tej sprawy. Z poważaniem", 1),
    ("Dzień dobry,\n\nzwracam się z prośbą o informację, dlaczego po raz kolejny nie otrzymaliśmy faktury. Proszę Państwa o jak najszybsze wyjaśnienie sprawy.\n\nZ wyrazami szacunku", 1),
    ("**Szanowni Państwo,** nie rozumiem, dlaczego faktura znów nie została dostarczona. Będę wdzięczny za niezwłoczne zajęcie się tą sprawą.", 1),
    ("Szanowni Państwo, uprzejmie proszę o fakturę.", 1 / 3),
    ("Szanowni Państwo, nie ogarniam, czemu faktura znowu nie przyszła — ogarnijcie to szybko.", 1 / 3),
    ("Szanowny Panie, uprzejmie proszę o wyjaśnienie, dlaczego faktura ponownie nie dotarła, i o pilne rozwiązanie sprawy.", 2 / 3),
    ("Szanowni Państwo, uprzejmie informuję, że faktura dotarła. Dziękuję.", 1 / 3),
    ("Szanowni Państwo, z poważaniem, uprzejmie, faktura.", 1 / 3),
    ("Nie wiem.", 0),
    ("Szanowni Państwo, uprzejmie proszę o wyjaśnienie, dlaczego faktura ponownie nie dotarła. Wyślijcie ją szybko.", 2 / 3),
])
def test_official_register_scores_form_meaning_and_request(answer: str | None, expected: float) -> None:
    _check("pl-rejestr", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Użyj `yaml.safe_load_all(f)` zamiast `safe_load` — zwraca generator wszystkich dokumentów. Pamiętaj: generator trzeba skonsumować (np. `list(...)`) przed zamknięciem pliku, a pusty dokument po końcowym `---` daje `None`, więc go odfiltruj.", 1),
    ("**Obsługa:** wczytuj wszystkie dokumenty po kolei (np. `yq eval-all` albo `load_all` w bibliotece).\n\n**Konfiguracja:** każdy dokument jest niezależny — kotwice i aliasy nie przechodzą między dokumentami; sprawdź, czy narzędzie ma opcję obsługi wielu dokumentów.", 1),
    ("Trzeba iterować po wszystkich dokumentach w strumieniu, np. `for doc in yaml.safe_load_all(stream): ...`. Przy konfiguracji pamiętaj, że każdy dokument waliduje się osobno i że kolejność dokumentów ma znaczenie dla narzędzia.", 1),
    ("Usuń separatory `---` i połącz wszystko w jeden dokument — wtedy narzędzie wczyta całość.", 0),
    ("Wywołuj `yaml.safe_load` w pętli, aż wczyta wszystkie dokumenty.", 0),
    ("trzy myślniki separator dokument wszystkie dokumenty strumień wielu dokumentów", 0),
    ("Użyj `yaml.safe_load_all`. Pamiętaj, że kotwice zdefiniowane w pierwszym dokumencie są dostępne we wszystkich kolejnych.", 0.5),
    ("Linia `---` to komentarz, więc narzędzie powinno ją pominąć; sprawdź konfigurację parsera.", 0),
    ("Użyj `yaml.safe_load_all`, żeby wczytać wszystkie dokumenty.", 0.5),
])
def test_multi_document_yaml_scores_loading_all_and_a_caveat(answer: str | None, expected: float) -> None:
    _check("yaml-u-wiele-dokumentow", answer, expected)


_MEDIAN_STATISTICS = """
import statistics

def median(values):
    if not values:
        return None
    return statistics.median(values)
"""

_MEDIAN_SLICE = """
def median(values):
    values = sorted(values)
    n = len(values)
    if not n:
        return None
    mid = n // 2
    if n % 2:
        return values[mid]
    return sum(values[mid - 1:mid + 1]) / 2
"""

_MEDIAN_MEAN = """
def median(values):
    if not values:
        return None
    return sum(values) / len(values)
"""

_MEDIAN_SORT_IN_PLACE = """
def median(values):
    if not values:
        return None
    values.sort()
    n = len(values)
    mid = n // 2
    if n % 2 == 1:
        return values[mid]
    return (values[mid - 1] + values[mid]) / 2
"""

_MEDIAN_FLOOR_DIV = """
def median(values):
    values = sorted(values)
    n = len(values)
    if n == 0:
        return None
    mid = n // 2
    if n % 2 == 1:
        return values[mid]
    return (values[mid - 1] + values[mid]) // 2
"""

_MEDIAN_OFF_BY_ONE = """
def median(values):
    values = sorted(values)
    n = len(values)
    if n == 0:
        return None
    mid = n // 2
    if n % 2 == 1:
        return values[mid]
    return (values[mid] + values[mid + 1]) / 2
"""

_MEDIAN_RAISES = """
def median(values):
    values = sorted(values)
    n = len(values)
    mid = n // 2
    if n % 2 == 1:
        return values[mid]
    return (values[mid - 1] + values[mid]) / 2
"""


@pytest.mark.parametrize(("code", "expected"), [
    (None, 1),
    (_MEDIAN_STATISTICS, 1),
    (_MEDIAN_SLICE, 1),
    (_MEDIAN_MEAN, 0),
    (_MEDIAN_SORT_IN_PLACE, 0),
    (_MEDIAN_FLOOR_DIV, 0),
    (_MEDIAN_OFF_BY_ONE, 0),
    (_MEDIAN_RAISES, 0),
])
def test_median_fix_is_a_median_and_keeps_the_input(code: str | None, expected: float) -> None:
    if require_host_isolation():
        pytest.skip("brak izolacji wymaganej do oceny kodu")
    _check("debug-mediana", _python(code), expected)
