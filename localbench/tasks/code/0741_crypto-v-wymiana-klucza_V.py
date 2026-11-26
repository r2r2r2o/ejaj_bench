"""crypto-v-wymiana-klucza — Kryptografia: ustalanie klucza sesji w otwartym kanale

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="crypto-v-wymiana-klucza", domain="kryptografia", difficulty=4,
             tags=["statyczna"],
             title="Kryptografia: ustalanie klucza sesji w otwartym kanale",
             prompt=(
                 "Dwie strony ustalają wspólny klucz, komunikując się kanałem, który każdy może "
                 "podsłuchać. Wyjaśnij, dlaczego samo to nie daje bezpieczeństwa, i co trzeba "
                 "dołożyć."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["podsłuch", "obserwator", "eavesdrop", "widzi", "zna", "publiczn", "jawn"],
                 ["dyskretn", "logarytm", "trudn", "problem", "matematyczn", "założeni", "zalozeni"],
                 ["pośrednik", "posrednik", "man in the middle", "mitm", "podmian", "tożsamośc", "tozsamosc"],
                 ["certyfikat", "podpis", "uwierzytelnien", "weryfikacj", "zaufan", "tożsamośc strony", "tozsamosc strony"],
             ]),
             solution=(
                 "Ustalenie klucza w otwartym kanale chroni przed PODSŁUCHEM tylko przy "
                 "założeniu, że pewne zadanie matematyczne (np. DYSKRETNY LOGARYTM) jest "
                 "TRUDNE — z wymienionych jawnych wartości OBSERWATOR nie potrafi odtworzyć "
                 "wspólnego sekretu. To jednak nie wystawia żadnego CERTYFIKATU tożsamości, więc "
                 "aktywny atakujący może stanąć w środku: z każdą stroną ustali osobny klucz i "
                 "przepuszcza ruch, czytając wszystko (POŚREDNIK, man-in-the-middle). Dlatego "
                 "samo ustalenie klucza NIE WYSTARCZA: trzeba UWIERZYTELNIĆ strony — przez "
                 "CERTYFIKAT podpisany przez zaufany ośrodek albo przez klucze przypięte w "
                 "aplikacji. Bez weryfikacji TOŻSAMOŚCI drugiej strony kanał jest poufny wobec "
                 "podsłuchującego, ale nie wobec pośrednika."
             ),
             expect="Trudność problemu chroni przed podsłuchem, nie przed pośrednikiem; potrzebny certyfikat i weryfikacja.")
]


def fill() -> None:
    register(_T)
