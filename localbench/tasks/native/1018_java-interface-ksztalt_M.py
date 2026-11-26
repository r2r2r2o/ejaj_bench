"""java-interface-ksztalt — Java: interfejs i implementacja

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="java-interface-ksztalt", domain="java", kind="java", difficulty=3,
             title="Java: interfejs i implementacja",
             prompt=("Zdefiniuj interfejs `Ksztalt` z metodą `double pole()`. Zaimplementuj go w klasie "
                     "`Kwadrat` (bok 4). Wypisz `Pole: 16.0`. Wszystko w jednym pliku (klasa publiczna "
                     "`Main`). Zwróć kod w ```java."),
             expected_stdout=["Pole: 16.0"],
             max_tokens=500,
             solution='''interface Ksztalt {
        double pole();
    }

    class Kwadrat implements Ksztalt {
        private final double bok;
        Kwadrat(double bok) { this.bok = bok; }
        public double pole() { return bok * bok; }
    }

    public class Main {
        public static void main(String[] args) {
            Ksztalt k = new Kwadrat(4);
            System.out.println("Pole: " + k.pole());
        }
    }''')
]


def fill() -> None:
    register(_T)
