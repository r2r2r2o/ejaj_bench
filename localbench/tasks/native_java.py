"""Zadania z Javy — oceniane przez realną kompilację (javac) i uruchomienie (java)."""
from __future__ import annotations

from . import Task, register

def fill() -> None:
    register([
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
    }'''),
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
    }'''),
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
    }'''),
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
    }'''),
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
    }'''),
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
    }'''),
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
    }'''),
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
    }'''),
    ])
