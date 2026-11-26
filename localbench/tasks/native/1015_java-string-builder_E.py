"""java-string-builder — Java: StringBuilder

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="java-string-builder", domain="java", kind="java", difficulty=2,
             title="Java: StringBuilder",
             prompt=("Napisz klasę `Main`, która zbuduje napis z liter 'a','b','c' używając "
                     "`StringBuilder` i wypisze `abc` oraz jego długość jako `dlugosc: 3`."
                     " Zwróć kod w ```java."),
             expected_stdout=["abc", "dlugosc: 3"],
             max_tokens=400,
             solution='''public class Main {
        public static void main(String[] args) {
            StringBuilder sb = new StringBuilder();
            sb.append('a').append('b').append('c');
            System.out.println(sb.toString());
            System.out.println("dlugosc: " + sb.length());
        }
    }''')
]


def fill() -> None:
    register(_T)
