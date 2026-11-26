"""java-pulapka-equals — Pułapka Java: == vs equals

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="java-pulapka-equals", domain="java", kind="java", difficulty=3, tags=["edge"],
             title="Pułapka Java: == vs equals",
             prompt=("Napisz klasę `Main`, która zbuduje dwa napisy `\"abc\"` przez `new String(...)` "
                     "i wypisze wynik porównania `==` jako `==: false`, a `equals` jako `equals: true`."
                     " Zwróć kod w ```java."),
             expected_stdout=["==: false", "equals: true"],
             max_tokens=450,
             solution='''public class Main {
        public static void main(String[] args) {
            String a = new String("abc");
            String b = new String("abc");
            System.out.println("==: " + (a == b));
            System.out.println("equals: " + a.equals(b));
        }
    }''')
]


def fill() -> None:
    register(_T)
