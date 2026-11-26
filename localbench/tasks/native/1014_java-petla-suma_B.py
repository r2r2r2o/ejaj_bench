"""java-petla-suma — Java: pętla i suma

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="java-petla-suma", domain="java", kind="java", difficulty=1,
             title="Java: pętla i suma",
             prompt=("Napisz klasę `Main`, która policzy sumę liczb od 1 do 100 i wypisze "
                     "`Suma: 5050`. Zwróć kod w ```java."),
             expected_stdout=["Suma: 5050"],
             max_tokens=350,
             solution='''public class Main {
        public static void main(String[] args) {
            int s = 0;
            for (int i = 1; i <= 100; i++) s += i;
            System.out.println("Suma: " + s);
        }
    }''')
]


def fill() -> None:
    register(_T)
