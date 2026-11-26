"""java-hello-main — Java: metoda main (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="java-hello-main", domain="java", kind="java", difficulty=1,
             title="Java: metoda main (banalne)",
             prompt=("Napisz klasę `Main` z metodą `public static void main(String[] args)`, która "
                     "wypisze `Java dziala`. Zwróć kod w ```java."),
             expected_stdout=["Java dziala"],
             max_tokens=300,
             solution='''public class Main {
        public static void main(String[] args) {
            System.out.println("Java dziala");
        }
    }''')
]


def fill() -> None:
    register(_T)
