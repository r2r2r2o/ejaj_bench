"""azure-h-koszt-bezczynny — Azure: rachunek rośnie, choć aplikacja nie ma ruchu

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="azure-h-koszt-bezczynny", domain="azure", difficulty=3,
             tags=["statyczna"],
             title="Azure: rachunek rośnie, choć aplikacja nie ma ruchu",
             prompt=(
                 "Rachunek za środowisko testowe rośnie co miesiąc, mimo że nikt go nie używa. "
                 "Zasoby są zatrzymane. Wskaż dwa mechanizmy, które mimo to naliczają opłaty, "
                 "i sposób ich wyłączenia."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["dysk", "storage", "magazyn", "dane na dysku", "trwały", "trwaly"],
                 ["adres", "ip", "publiczny", "publiczne", "statyczn"],
                 ["zatrzymanie", "stop", "deallocat", "zwolnien", "przydział"],
                 ["usunięcie", "usunac", "usunąć", "skalowanie do zera", "automatyzacj", "harmonogram"],
             ]),
             solution=(
                 "Zatrzymanie maszyny nie usuwa dwóch rzeczy. Pierwsza: DYSKI i dane w MAGAZYNIE "
                 "są TRWAŁE i naliczane niezależnie od stanu maszyny — trzeba je USUNĄĆ albo "
                 "przenieść do tańszej warstwy. Druga: PUBLICZNY ADRES IP jest rezerwowany, "
                 "dopóki istnieje, i za nieużywany też się płaci. Sama operacja ZATRZYMANIA ma "
                 "dwa warianty — jeden zwalnia PRZYDZIAŁ sprzętu (deallocate), drugi tylko "
                 "wyłącza system, więc opłata za rdzenie zostaje. Rozwiązanie systemowe: "
                 "HARMONOGRAM/AUTOMATYZACJA, która usuwa środowisko poza godzinami pracy."
             ),
             expect="Trwałe dyski i zarezerwowany adres IP; deallocate vs stop oraz automatyzacja.")
]


def fill() -> None:
    register(_T)
