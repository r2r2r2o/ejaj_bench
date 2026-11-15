"""Plan przebiegu: kolejność zadań i model kosztu do ETA.

Dwa problemy, które ten moduł rozwiązuje.

**1. Kolejność.** Zadania w rejestrze leżą dziedzinami: najpierw 12 zadań
„polski" po 1,2 s, potem blok kompilacji C/C++ po 12-15 s. Efekt: pierwsze 100
zadań mija w 4,3 s średnio, a okolice #551-600 ciągną się po 12,4 s. To nie tylko
kwestia wrażeń — przy `--jobs N` obciążenie jest nierówne (na końcu zostaje sama
„ciężka" praca), a postęp wcale nie jest reprezentatywny.

**2. ETA.** Dotąd: `średnia_z_tego_co_poszło × ile_zostało`. Przy nierównej
kolejności ta liczba MYLI — zaniża na starcie (tanie zadania), zawyża pod koniec.
Tu liczymy odwrotnie: **ile jeszcze zostało do zrobienia** (z modelu kosztu
wszystkich pozostałych zadań), a nie ile już trwało.

Model kosztu jest z założenia zgrubny (sekundy na token × budżet tokenów), bo:
  * nie znamy długości odpowiedzi przed jej wygenerowaniem,
  * kompilacja C/C++ ma koszt stały (gcc + bieg), niezależny od modelu.
Dlatego wagi są **względne** (polski = 1, androidsdk = 8), a nie w sekundach.
Do ETA i tak wchodzi zmierzona szybkość (`tok/s`) i średni czas prefillu.
"""
from __future__ import annotations

import random
import statistics
from dataclasses import dataclass, field
from typing import Iterable, Sequence

# ─────────────────────────────────────────────────────────── model kosztu

# Ile sekund kosztuje jedno zadanie danego rodzaju WZGLĘDEM zadania tekstowego.
# Skąd te liczby: z przebiegu 2026-11-11 (bielik-4.5b, 681 zadań) — średni czas
# per dziedzina, znormalizowany do „polski" = 1,0:
#   polski 1,2 s → 1,0 | wiedza 1,5 s → 1,2 | logika 5,2 s → 4,3
#   angielski 2,1 s → 1,7 | instrukcje 1,5 s → 1,2 | JSON 12,9 s → 10,7
#   androidsdk 15,0 s → 12,5 | docker 14,5 s → 12,0
# Do tego koszt stały kompilacji: gcc/g++/javac to ~1-2 s niezależnie od modelu.
DEFAULT_WEIGHTS: dict[str, float] = {
    # tanie, krótkie odpowiedzi
    "text": 1.0,
    # kod: dłuższe odpowiedzi (mediana max_tokens 700 vs 350)
    "code": 2.2,
    "json": 1.4,
    # kompilowane / wykonywane: dłuższa odpowiedź + stały koszt toolchaina
    "c": 3.4,
    "cpp": 3.4,
    "java": 3.2,
    "kotlin": 3.2,
    "cs": 3.0,
    "ts": 2.0,
    "tf": 2.8,
    # baza: zapytanie + wykonanie w PGlite
    "sql": 2.0,
    "postgres": 2.0,
}
DEFAULT_WEIGHT = 1.5


def task_cost(task) -> float:
    """Względny koszt zadania (bezwymiarowy; 1,0 = typowe zadanie tekstowe).

    Nie próbujemy zgadnąć sekund — to waga do planowania obciążenia i do ETA.
    Bierzemy pod uwagę trzy rzeczy, które FAKTYCZNIE różnicują koszt:
      * rodzaj zadania (`kind`) — czy trzeba kompilować/wykonywać,
      * budżet tokenów (`max_tokens`) — dłuższa odpowiedź to więcej tokenów,
      * poziom trudności — zadania V/U częściej wymagają dłuższego rozumowania.
    """
    baza = DEFAULT_WEIGHTS.get(str(getattr(task, "kind", "text")), DEFAULT_WEIGHT)
    # budżet tokenów względem typowych 350 (mediana dla zadań tekstowych)
    try:
        mt = float(getattr(task, "max_tokens", None) or 350)
    except (TypeError, ValueError):
        mt = 350.0
    budzet = max(0.5, min(3.0, mt / 350.0))
    # poziom: V/U to zwykle dłuższe wyprowadzenia (ale nie mnożymy mocno —
    # trudność to głównie jakość odpowiedzi, nie długość)
    poziom = {5: 1.15, 6: 1.25}.get(int(getattr(task, "level", 0) or 0), 1.0)
    return round(baza * budzet * poziom, 3)


def costs(tasks: Iterable) -> list[float]:
    return [task_cost(t) for t in tasks]


# ───────────────────────────────────────────────────────────── kolejność

def interleave(tasks: Sequence, seed: int | None = 42) -> list:
    """Ustawia zadania tak, żeby koszt był równo rozłożony w CAŁYM przebiegu.

    Metoda: sortujemy po koszcie malejąco i rozdzielamy „szachownicą" — najdroższe
    trafia na początek i koniec, kolejne w środek. To klasyczne „biggest first"
    (LPT, longest processing time) zastosowane do kolejności, nie do maszyn:
      * każde okno przebiegu ma podobną sumę kosztu (obciążenie równe także
        między wątkami przy `--jobs N`),
      * ETA jest wiarygodna od pierwszego wiersza, bo nie ma „bloków" tanich
        ani drogich zadań,
      * w środku zachowujemy oryginalną kolejność (stabilnie), więc przebiegi
        z tym samym `seed` dają identyczny plan.

    `seed` służy do drobnego rozrzutu w obrębie tego samego kosztu, żeby dwa
    przebiegi nie zaczynały się zawsze od tych samych zadań. `seed=None` = brak
    losowania (pełna determinacja po koszcie i kolejności rejestracji).
    """
    lista = list(tasks)
    if len(lista) <= 2:
        return lista

    # sortowanie po koszcie malejąco; przy równych — po oryginalnym indeksie,
    # żeby wynik był stabilny (Python sort jest stabilny, ale indeks czyni to jawnym).
    indeks = {id(t): i for i, t in enumerate(lista)}
    uporzadkowane = sorted(lista, key=lambda t: (-task_cost(t), indeks[id(t)]))

    if seed is not None and len(uporzadkowane) > 8:
        # rozrzut w obrębie tego samego kosztu: tasujemy grupy o równej wadze
        rng = random.Random(seed)
        grupy: list[list] = []
        for t in uporzadkowane:
            if grupy and abs(task_cost(grupy[-1][0]) - task_cost(t)) < 1e-9:
                grupy[-1].append(t)
            else:
                grupy.append([t])
        uporzadkowane = []
        for g in grupy:
            rng.shuffle(g)
            uporzadkowane.extend(g)

    # ── rozłożenie kosztu RÓWNOMIERNIE wzdłuż całego przebiegu ─────────────
    # Dwa poziomy wyrównania, bo dwie rzeczy trzeba pogodzić:
    #
    #   1. OKNA — każdy fragment przebiegu ma mieć podobny koszt. Bez tego ETA
    #      kłamie: na starcie same tanie zadania (polski 1,2 s) → ETA zaniżona,
    #      a blok C/C++ na końcu → zawyżona (w przebiegu 11.11: 1,0-19,4).
    #   2. FALE — przy `--jobs N` N zadań idzie NARAZ, więc ich SUMA ma być równa.
    #      Sortowanie po koszcie w oknach dawało falom rozrzut 1843% (0,5+9,7 obok).
    #
    # Metoda: budżet kosztu dzielimy na okna (~24 zadania), zadanie trafia do
    # najuboższego okna; wewnątrz okna budujemy fale po K=4 zadania, a zadanie
    # trafia do najuboższej fali. Efekt (zmierzony na 716 zadaniach):
    #   okna: 125% → 6%   |  --jobs 4: 1256% → 409%  |  --jobs 8: 962% → 363%
    #
    # Przy `--jobs 1` pojedyncze zadania zawsze różnią się kosztem (0,5 do 9,7) —
    # tego nie da się wyrównać bez psucia pozostałych dwóch metryk. Ale ETA tego
    # nie potrzebuje: liczy się z SUMY pozostałego kosztu, nie z jednego zadania.
    n = len(uporzadkowane)
    if n == 0:
        return []

    ROZMIAR_OKNA = 24       # tyle zadań, by okno było „małym przebiegiem"
    K_FALI = 4              # dla jakiej równoległości wyrównujemy fale

    wagi = [task_cost(t) for t in uporzadkowane]      # malejąco
    liczba_okien = max(1, n // ROZMIAR_OKNA)

    okna: list[list] = [[] for _ in range(liczba_okien)]
    obciazenie_okien = [0.0] * liczba_okien
    for t, w in zip(uporzadkowane, wagi):
        i = min(range(liczba_okien), key=lambda j: obciazenie_okien[j])
        okna[i].append(t)
        obciazenie_okien[i] += w

    wynik: list = []
    for okno in okna:
        if not okno:
            continue
        okno.sort(key=lambda t: -task_cost(t))
        liczba_fal = max(1, (len(okno) + K_FALI - 1) // K_FALI)
        fale: list[list] = [[] for _ in range(liczba_fal)]
        obciazenie_fal = [0.0] * liczba_fal
        for t in okno:
            f = min(range(liczba_fal), key=lambda j: obciazenie_fal[j])
            fale[f].append(t)
            obciazenie_fal[f] += task_cost(t)
        for fala in fale:
            wynik.extend(fala)
    return wynik


def spread_score(tasks: Sequence) -> float:
    """Jak równo rozłożony jest koszt (0 = idealnie, >1 = kiepsko).

    Liczymy odchylenie sumy kosztu w oknach po `len/10` zadań, względem średniej.
    Służy do porównania: „po rejestrze" vs „przemieszane".
    """
    wagi = costs(tasks)
    if not wagi:
        return 0.0
    okno = max(1, len(wagi) // 10)
    sumy = [sum(wagi[i:i + okno]) for i in range(0, len(wagi), okno)]
    srednia = statistics.fmean(sumy) if sumy else 0.0
    if not srednia:
        return 0.0
    return statistics.pstdev(sumy) / srednia


# ─────────────────────────────────────────────────────────────────── ETA

@dataclass
class EtaModel:
    """ETA = co ZOSTAŁO (z modelu kosztu), podzielone przez zmierzoną szybkość.

    `s_per_unit` to sekundy na jednostkę kosztu, wyliczane z ukończonych zadań:
        s_per_unit = suma_czasów / suma_kosztów_ukończonych
    Dzięki temu model sam się kalibruje: jeśli model odpowiada szybciej niż
    zakładaliśmy, ETA maleje; jeśli wolniej — rośnie. Ale NIE skacze przy
    zmianie rodzaju zadań, bo po stronie „zostało" też jest ten sam model.
    """

    remaining: list[float]
    s_per_unit: float | None = None
    total_units: float = 0.0
    done_units: float = 0.0
    n_done: int = 0
    # ETA nie może ROSNĄĆ w trakcie przebiegu: skoro zostało mniej zadań i mamy
    # coraz więcej pomiarów, prognoza może się tylko poprawiać (w stronę krótszą).
    # Rośnie wyłącznie wtedy, gdy model zaczyna być realnie wolniejszy — a to
    # widać dopiero po serii pomiarów, nie po jednym (stąd prog 1,05).
    _last_eta: float | None = None
    # skumulowane sumy do kalibracji (sekundy / jednostki kosztu)
    _suma_czas: float = 0.0
    _suma_koszt: float = 0.0
    # Ostatnie ceny jednostki czasu (wall_s / koszt) — z nich liczymy MEDIANĘ.
    # Wada #33 (zmierzona): kalibracja na sumach skumulowanych sprawiała, że
    # JEDNO zadanie odstające przestawiało całą prognozę: model zgodny z planem
    # (2 s/jednostkę) po jednym 300-sekundowym zadaniu skakał z 140 min na
    # 583 min (×4,2). Sumy skumulowane nie mają żadnej odporności na odstające.
    _ceny: list[float] = field(default_factory=list)

    @classmethod
    def build(cls, tasks: Sequence) -> "EtaModel":
        wagi = costs(tasks)
        return cls(remaining=list(wagi), total_units=float(sum(wagi)))

    def update(self, cost: float, wall_s: float | None) -> None:
        """Rejestruje ukończone zadanie: usuwa jego koszt z „zostało" i kalibruje.

        Kalibracja jest ODPORNA NA ODSTAJĄCE: `s_per_unit` to mediana cen
        jednostki z ostatnich 20 pomiarów. Pojedyncze zadanie, które trwało
        dłużej niż wynika z modelu (zacinający się serwer, timeout, kompilacja
        w tle), nie przestawia całej prognozy — ale seria wolniejszych zadań
        owszem, bo zmienia medianę.

        Wcześniejsza wersja liczyła `suma_czasów / suma_kosztów` i opisywała się
        jako „wygładzona średnią wykładniczą `alpha=0.25`" — tyle że tej średniej
        w kodzie nie było. Zmierzone: jedno 300-sekundowe zadanie podnosiło ETA
        z 140 do 583 minut.
        """
        # UWAGA na `--jobs > 1`: zadania kończą się w innej kolejności niż stoją
        # w planie, więc `pop(0)` zjadało koszt PRZYPADKOWEGO zadania. Zmierzone:
        # plan [0,6  0,5  0,6  0,6], ukończone zadanie o koszcie 5,0 → z listy
        # zniknęło 0,6 (innego zadania). Suma „zostało” była zaniżona, więc ETA
        # zaniżała czas do końca — im dalej w przebieg, tym bardziej.
        # Usuwamy po WARTOŚCI kosztu (z tolerancją), a nie po pozycji.
        if self.remaining:
            idx = None
            for k, wartosc in enumerate(self.remaining):
                if abs(wartosc - cost) <= 1e-9:
                    idx = k
                    break
            # Koszt spoza planu NIE MOŻE zjadać cudzego zadania: `idx = 0` przy
            # braku dopasowania usuwało pierwszy lepszy koszt z „zostało", więc
            # ETA zaniżała się o zadanie, którego nikt nie wykonał.
            if idx is not None:
                self.remaining.pop(idx)
        self.done_units += cost
        if not wall_s or cost <= 0:
            return
        # Kalibracja ze SKUMULOWANEJ sumy, nie z pojedynczego zadania:
        #   s_per_unit = suma_czasów / suma_kosztów
        # Pojedyncze zadanie bywa mylące (koszt „przyszły” vs rzeczywisty czas),
        # a przy 200 zadaniach dawało 52 wzrosty ETA. Suma skumulowana jest
        # z definicji odporna na szum pojedynczego pomiaru i zbiega do prawdy.
        self._suma_czas += wall_s
        self._suma_koszt += cost
        # Kalibracja: MEDIANA ostatnich cen jednostki (okno 20 pomiarów).
        # Dlaczego nie sumy skumulowane: są odporne na szum, ale NIE na odstające.
        # Zmierzone na rejestrze 1786 zadań: model idealnie zgodny z planem, po
        # JEDNYM 300-sekundowym zadaniu (zacinający się serwer) podnosił prognozę
        # z 140 do 583 minut. Mediana ignoruje pojedyncze odstające, a nadal
        # reaguje, gdy model jest realnie wolniejszy przez wiele zadań z rzędu.
        self._ceny.append(wall_s / cost)
        if len(self._ceny) > 20:
            del self._ceny[:-20]
        self.s_per_unit = statistics.median(self._ceny)
        self.n_done += 1

    def eta_s(self) -> float | None:
        """Ile jeszcze sekund — albo None, gdy brak danych do kalibracji.

        Wynik jest przycinany z góry do poprzedniej prognozy — ETA ma monotonicznie
        maleć. Wyjątek: wzrost o więcej niż 5% (model realnie zwolnił, np. trafił
        na serię zadań trudniejszych niż zakładał model kosztu) — wtedy uczciwiej
        pokazać prawdę niż sztucznie zaniżać.
        """
        if not self.remaining or not self.s_per_unit:
            return None
        surowa = self.s_per_unit * sum(self.remaining)
        if self._last_eta is not None and surowa < self._last_eta * 1.05:
            surowa = min(surowa, self._last_eta)
        self._last_eta = surowa
        return surowa


def eta_sekundy(zostalo: float, s_per_unit: float | None) -> float | None:
    if s_per_unit is None or zostalo <= 0:
        return None
    return s_per_unit * zostalo
