# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=cs-ef-core
# verifier_kind=exec
# execution_requirement=if_cs_compile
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
# leakage_shape=kod
# === TASK-SPEC-V3 END ===
"""cs-ef-core — EF Core: zapytanie i N+1

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re
from localbench.tasks import cs_static, Task, register

def _cs_ef_static(text: str, reference: str = '') -> tuple[float, str]:
    # F0499: filtr (Where) i kierunek sortowania (Descending) to osobne
    # twarde wymogi; filtr po materializacji to ten sam błąd co jego brak.
    body = text or ''
    base = cs_static(
        required=['\\.Include\\s*\\(\\s*\\w+\\s*=>', '\\.AsNoTracking\\s*\\(\\s*\\)',
                  'ToListAsync\\s*\\(|ToList\\s*\\(\\s*\\)', 'async\\s+Task<List<',
                  '\\.Where\\s*\\(', 'OrderByDescending'],
        forbidden=['\\.Result\\b', 'ToList\\(\\)\\s*\\.\\s*Include',
                   'ToList(Async)?\\s*\\([^)]*\\)\\s*\\.\\s*Where'],
    )(text, reference)
    if re.search(r'\.Where\s*\(', body) is None:
        return min(base[0], 0.5), base[1] + ' | brak filtra Where (cała tabela)'
    if re.search(r'OrderByDescending', body) is None:
        return min(base[0], 0.5), base[1] + ' | brak sortowania malejącego'
    return base

CS_ONLY = "Zwróć tylko kod C# w bloku ```csharp, bez wyjaśnień."

_T: list[Task] = [
    Task(
        key="cs-ef-core", domain="csharp", level=3, lang="pl",
        title="EF Core: zapytanie i N+1",
        prompt=(
            "Masz `DbContext` z `DbSet<Order> Orders` i `DbSet<OrderItem> Items` (Order ma kolekcję Items). "
            "Napisz metodę EF Core zwracającą listę zamówień z klientem `x` wraz z pozycjami, używając "
            "`Include`/`ThenInclude` i `AsNoTracking()`; nie pobieraj całej tabeli. Wynik posortuj po dacie malejąco.\n"
            + CS_ONLY
        ),
        max_tokens=800, kind="cs",
        evaluator=_cs_ef_static,
        solution="""
public async Task<List<Order>> GetAsync(int customerId, CancellationToken ct) =>
    await _context.Orders
        .Include(o => o.Items)
        .AsNoTracking()
        .Where(o => o.CustomerId == customerId)
        .OrderByDescending(o => o.CreatedAt)
        .ToListAsync(ct);
""",
        expect="""
public async Task<List<Order>> GetAsync(int customerId, CancellationToken ct) =>
    await _context.Orders
        .Include(o => o.Items)
        .AsNoTracking()
        .Where(o => o.CustomerId == customerId)
        .OrderByDescending(o => o.CreatedAt)
        .ToListAsync(ct);
""",
    )
]


def fill() -> None:
    register(_T)
