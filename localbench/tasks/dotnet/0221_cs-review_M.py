# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=cs-review
# verifier_kind=consistency
# execution_requirement=none
# capability_group=kod_natywny_dotnet
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""cs-review — Code review kodu C#

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _eval_cs_review(text: str) -> tuple[float, str]:
    # F0504: problem liczy się tylko w PARZE z poprawką o właściwym
    # kierunku — same API-keywordy (także w radach odwrotnych) nie punktują.
    body = (text or "").lower()
    p1 = any(k in body for k in ("tolist()", "tolist", "całej tabeli", "calej tabeli",
                                 "wszystkie zamówienia", "wszystkie zamowienia", "materializ",
                                 "w pamięci", "w pamieci"))
    r1 = any(k in body for k in ("filtr powinien być w iqueryable", "filtr powinien byc w iqueryable",
                                 "przed tolist", "przedtolist", "filtruj w bazie", "filtr w bazie",
                                 "where przed", "nie pobieraj", "dopiero po filtr", "po where"))
    p2 = any(k in body for k in ("appdbcontext", "dbcontext", "kontekst"))
    r2 = any(k in body for k in ("wstrzykiw", "wstrzykni", "dependency injection",
                                 "using", "dispose", "scoped", "factory",
                                 "nie tworz", "nie twórz", "nie ręcznie", "nie recznie"))
    p3 = "tracking" in body or "śledzen" in body or "sledzen" in body
    r3 = any(k in body for k in ("asnotracking", "no-tracking", "notracking",
                                 "bez trackingu", "bez śledzenia", "bez sledzenia", "wyłącz tracking",
                                 "wylacz tracking", "wyłącz śledzenie", "wylacz sledzenie"))
    # Rady odwrotne jawnie zaprzeczają poprawkom — zerują swój problem.
    odw1 = any(k in body for k in ("więcej tolist", "wiecej tolist", "zostaw tolist",
                                   "dodaj tolist", "wszystko w pamięci", "wszystko w pamieci",
                                   "najwcześniej", "najwczesniej", "im wcześniej", "im wczesniej",
                                   "filtruj dopiero w pamięci", "filtruj dopiero w pamieci"))
    odw2 = any(k in body for k in ("twórz ręcznie", "tworz recznie", "ręcznie przez new",
                                   "recznie przez new", "di tylko spowalnia", "bez di", "usuń using",
                                   "usun using", "nie wywołuj dispose", "nie wywoluj dispose"))
    odw3 = any(k in body for k in ("włącz śledzenie", "wlacz sledzenie", "włącz tracking",
                                   "wlacz tracking", "tracking jest dobry", "tracking jest potrzebny",
                                   "dodaj tracking", "wymuś tracking", "wymus tracking"))
    s1 = p1 and r1 and not odw1
    s2 = p2 and r2 and not odw2
    s3 = p3 and r3 and not odw3
    hits = sum((s1, s2, s3))
    return hits / 3, "pary diagnoza+poprawka: " + ", ".join(
        n for n, v in (("tolist→iqueryable", s1), ("dbcontext→di/using", s2),
                       ("tracking→notracking", s3)) if v)

_T: list[Task] = [
    Task(
        key="cs-review", domain="csharp", level=3, lang="pl",
        title="Code review kodu C#",
        prompt=(
            "Wskaż trzy problemy w poniższym kodzie C# i zaproponuj poprawki (każdy w osobnej linii):\n\n"
            "```csharp\n"
            "public class OrderService {\n"
            "    public List<Order> Get(int id) {\n"
            "        var db = new AppDbContext();\n"
            "        var all = db.Orders.ToList();\n"
            "        return all.Where(o => o.CustomerId == id).ToList();\n"
            "    }\n"
            "}\n"
            "```"
        ),
        max_tokens=1000,
        evaluator=lambda text, _r=(""): _eval_cs_review(text),
        expect=("1) ToList() jest wywołane przed filtrem — pobiera całą tabelę; filtr powinien być w IQueryable.\n"
                "2) AppDbContext nie jest zwalniany (brak using/Dispose) — powinien być wstrzykiwany przez DI, nie tworzony ręcznie.\n"
                "3) Brak AsNoTracking — zbędny tracking encji obniża wydajność."),
    )
]


def fill() -> None:
    register(_T)
