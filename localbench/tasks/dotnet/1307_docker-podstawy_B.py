"""docker-podstawy — Docker: obraz vs kontener, warstwy (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="docker-podstawy", domain="docker", kind="text", difficulty=1,
             tags=["statyczna"],
             title="Docker: obraz vs kontener, warstwy (banalne)",
             prompt=("Czym różni się obraz od kontenera? Co to są warstwy i dlaczego kolejność "
                     "instrukcji w Dockerfile ma znaczenie dla cache?"),
             max_tokens=900,
             evaluator=must_have([
                 ['niezmienny', 'read-only', 'szablon', 'nie ulega zmianie'],
                 ['warstwa zapisywalna', 'zapisywaln', 'warstwa do zapisu', 'zmiany znikaja'],
                 ['przebudow', 'unieważnia', 'uniewaznia', 'wszystkie późniejsze'],
                 ['kolejność', 'kolejnosc', 'od najrzadziej', 'najpierw zależności'],
             ]),
             expect="Obraz to niezmienny szablon (read-only warstwy), kontener to uruchomiona "
                    "instancja z dodatkową warstwą zapisywalną. Każda instrukcja Dockerfile tworzy "
                    "warstwę; zmiana wcześniejszej unieważnia cache wszystkich kolejnych — dlatego "
                    "`COPY requirements.txt` + `pip install` daje się przed `COPY . .`.",
             solution='Obraz = niezmienny szablon z warstw read-only; kontener = uruchomiony obraz + warstwa zapisywalna, w której zmiany znikają po usunięciu kontenera. Każda instrukcja to warstwa i punkt cache — zmiana wcześniejszej przebudowuje wszystkie późniejsze, więc kolejność ma znaczenie: najpierw zależności, potem kod, żeby cache działał.')
]


def fill() -> None:
    register(_T)
