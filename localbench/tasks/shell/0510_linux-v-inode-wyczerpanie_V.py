"""linux-v-inode-wyczerpanie — Linux: brak miejsca mimo wolnego dysku

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="linux-v-inode-wyczerpanie", domain="linux", difficulty=4,
             title="Linux: brak miejsca mimo wolnego dysku",
             prompt=(
                 "Zapis pliku kończy się komunikatem o braku miejsca, choć narzędzie do zajętości "
                 "pokazuje dużo wolnego. Wyjaśnij możliwe przyczyny i sposób diagnozy."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["inode", "i-węzł", "i-węzł"],
                 ["milion", "dużo małych", "wiele małych plików"],
                 ["df -i", "df -i"],
                 ["usunięt", "otwart", "trzymany przez proces", "lsof"],
                 ["zarezerwowan", "5%", "root", "tune2fs"],
                 ["przydział", "quota", "limit", "cgroup"],
             ]),
             solution=(
                 "Najczęstsza przyczyna to wyczerpanie I-WĘZŁÓW: jeśli powstało bardzo dużo MAŁYCH "
                 "plików, skończyły się numery, choć bajty są wolne. Diagnoza: `df -i` obok zwykłego "
                 "`df -h`. Druga przyczyna to pliki USUNIĘTE, ale nadal TRZYMANE PRZEZ PROCES — "
                 "miejsce wraca dopiero po zamknięciu deskryptora, co pokazuje `lsof +L1`. Trzecia: "
                 "zajęta przestrzeń ZAREZERWOWANA dla roota (domyślnie 5%) albo PRZYDZIAŁ z quoty "
                 "lub limitu cgroup, których zwykłe liczenie nie pokazuje."
             ),
             expect="Inody (df -i), usunięte ale otwarte pliki (lsof), rezerwa roota, quota.")
]


def fill() -> None:
    register(_T)
