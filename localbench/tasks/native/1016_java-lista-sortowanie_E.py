"""java-lista-sortowanie — Java: ArrayList i sortowanie

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="java-lista-sortowanie", domain="java", kind="java", difficulty=2,
             title="Java: ArrayList i sortowanie",
             prompt=("Napisz klasę `Main`, która wstawi do `ArrayList<Integer>` liczby 5,2,8,1, "
                     "posortuje je rosnąco (`Collections.sort` lub `List.sort`) i wypisze "
                     "`1 2 5 8`. Zwróć kod w ```java."),
             expected_stdout=["1 2 5 8"],
             max_tokens=450,
             solution='''import java.util.ArrayList;
    import java.util.Collections;

    public class Main {
        public static void main(String[] args) {
            ArrayList<Integer> l = new ArrayList<>();
            for (int x : new int[]{5, 2, 8, 1}) l.add(x);
            Collections.sort(l);
            StringBuilder sb = new StringBuilder();
            for (int i = 0; i < l.size(); i++) sb.append(i == 0 ? "" : " ").append(l.get(i));
            System.out.println(sb);
        }
    }''')
]


def fill() -> None:
    register(_T)
