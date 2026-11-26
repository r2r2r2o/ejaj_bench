"""logo-h-grubosc-piora — Logo: grubość pióra a rozmiar figury (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key='logo-h-grubosc-piora', domain='logo', difficulty=3, tags=["edge"],
             title='Logo: grubość pióra a rozmiar figury (H)',
             prompt='Zmieniono grubość pióra (setpensize) i figura przestała się domykać w tym samym punkcie. Czy to możliwe i dlaczego?',
             max_tokens=900,
             # F0456: uniwersalna „reguła 360°" jest fałszywa (marsz tam i z powrotem
             # wraca do punktu przy sumie 180°; 12 × 30° z jednym dłuższym bokiem
             # daje 360° bez domknięcia). Liczy się suma wektorów, nie same kąty.
             # Kanoniczna fałszywa regułka to błędna teza.
             evaluator=reject_specific_claim(must_have([
                 ['setpensize', 'tor żółwia', 'tor zolwia', 'nie zmienia toru'],
                 ['nie zmienia', 'nie wpływa', 'nie przesuwa', 'środka', 'srodka'],
                 ['liczba kroków', 'liczba powtórzeń', 'liczba powtorzen', 'powtórzeń',
                  'powtorzen', 'repeat', 'inny kąt', 'inny kat', 'zaokrąglenie',
                  'zaokraglenie', 'krok ułamkowy', 'krok ulamkowy', 'długość kroku',
                  'dlugosc kroku', 'suma wektorów', 'suma wektorow', 'wektor'],
                 ['kierunek a pozycja', 'kierunek a pozycja', 'kierunek wraca',
                  'pozycja', 'pozycji', 'optycznie', 'optyczn', 'wystaje',
                  'wygląda jak', 'wyglada jak', 'wyłącznie na wygląd',
                  'wylacznie na wyglad', 'samo 360', 'sama suma', 'nie wystarcza',
                  'nie wystarczy'],
             ]), [r"suma katow (musi byc|musi wynosic|musi dawac) wielokrotnoscia 360"]),
             solution='Sama GRUBOŚĆ pióra (setpensize) nie zmienia toru żółwia ani pozycji końcowej — rysuje się grubiej, ale wektory kroków pozostają te same, więc figura domyka się w tym samym punkcie. Jeśli jednak figura przestała się domykać, przyczyną jest coś innego: zmieniona liczba kroków albo powtórzeń (repeat), inny KĄT (np. 90 zamiast 72 dla pięciokąta), zaokrąglenie przy dzieleniu kąta, albo krok ułamkowy. Domknięcie pozycji to ZEROWA SUMA WEKTORÓW — sama suma skrętów 360° gwarantuje tylko powrót kierunku i nie wystarcza: marsz tam i z powrotem wraca do punktu przy sumie 180°, a dwanaście skrętów po 30° z jednym dłuższym bokiem daje 360° bez domknięcia. Grubość pióra wpływa WYŁĄCZNIE na wygląd linii, a przy bardzo dużej grubości może optycznie „wystawać” poza narysowany wielokąt, co wygląda jak niedomknięcie.',
             expect='Grubość pióra nie zmienia toru ani pozycji — domykanie to zerowa suma wektorów; samo 360° zwraca tylko kierunek. Gruba linia może optycznie wystawać.')
]


def fill() -> None:
    register(_T)
