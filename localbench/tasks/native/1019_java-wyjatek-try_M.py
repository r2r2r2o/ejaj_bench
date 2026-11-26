"""java-wyjatek-try — Java: wyjątki i finally

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="java-wyjatek-try", domain="java", kind="java", difficulty=3,
             title="Java: wyjątki i finally",
             prompt=("Napisz klasę `Main`, która w bloku `try` dzieli 10 przez 0, przechwytuje "
                     "`ArithmeticException` i wypisze `Przechwycono`, a w `finally` wypisze `Koniec`."
                     " Zwróć kod w ```java."),
             expected_stdout=["Przechwycono", "Koniec"],
             max_tokens=400,
             solution='''public class Main {
        public static void main(String[] args) {
            try {
                int x = 10 / 0;
                System.out.println(x);
            } catch (ArithmeticException e) {
                System.out.println("Przechwycono");
            } finally {
                System.out.println("Koniec");
            }
        }
    }''')
]


def fill() -> None:
    register(_T)
