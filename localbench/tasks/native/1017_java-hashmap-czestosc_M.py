"""java-hashmap-czestosc — Java: HashMap — częstości

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="java-hashmap-czestosc", domain="java", kind="java", difficulty=3,
             title="Java: HashMap — częstości",
             prompt=("Policz częstości znaków w napisie `\"aba\"` używając `HashMap<Character,Integer>` "
                     "i wypisz `a=2` oraz `b=1`. Kolejność nie ma znaczenia — wypisz w dwóch liniach."
                     " Zwróć kod w ```java."),
             expected_stdout=["a=2", "b=1"], stdout_unordered=True,
             max_tokens=800,
             solution='''import java.util.HashMap;
    import java.util.Map;
    import java.util.TreeMap;

    public class Main {
        public static void main(String[] args) {
            String s = "aba";
            Map<Character, Integer> m = new HashMap<>();
            for (char c : s.toCharArray()) m.merge(c, 1, Integer::sum);
            for (Map.Entry<Character, Integer> e : new TreeMap<>(m).entrySet())
                System.out.println(e.getKey() + "=" + e.getValue());
        }
    }''')
]


def fill() -> None:
    register(_T)
