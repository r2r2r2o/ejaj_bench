# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=asp-controller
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
"""asp-controller — ASP.NET Core: kontroler REST

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re
from localbench.tasks import cs_static, Task, register

def _asp_controller(text: str, reference: str = '') -> tuple[float, str]:
    # F0507: gałąź null musi prowadzić do NotFound — odwrócony warunek
    # (NotFound dla istniejącego) to błąd mimo wszystkich cue.
    body = text or ''
    base = cs_static(
        required=[r"\[ApiController\]", r"\[Route\s*\(", r"async\s+Task<",
                  r"CreatedAtAction", r"NotFound\s*\(", r"await\s+"],
        required_any=[r"\[FromBody\]", r"ActionResult<", r"IActionResult"],
    )(text, reference)
    ok = (
        re.search(r'is\s+null\s*\?\s*NotFound\s*\(\s*\)', body) is not None
        or re.search(r'is\s+not\s+null\s*\?\s*Ok\s*\(', body) is not None
        or re.search(r'==\s*null\s*\?\s*NotFound\s*\(\s*\)', body) is not None
        or re.search(r'!=\s*null\s*\?\s*Ok\s*\(', body) is not None
        or re.search(r'if\s*\([^)]*is\s+null[^)]*\)\s*\{?\s*return\s+NotFound\s*\(\s*\)', body) is not None
        or re.search(r'if\s*\([^)]*!=\s*null[^)]*\)\s*\{?\s*return\s+Ok\s*\(', body) is not None
    )
    if not ok:
        return min(base[0], 0.5), base[1] + ' | gałąź null nie prowadzi do NotFound'
    return base

_T: list[Task] = [
    Task(
        key="asp-controller", domain="csharp", level=2, lang="pl",
        title="ASP.NET Core: kontroler REST",
        prompt=(
            "Napisz kontroler ASP.NET Core `TasksController` z endpointami: `GET /api/tasks` (200), "
            "`GET /api/tasks/{id}` (404 gdy brak), `POST /api/tasks` (201 + `CreatedAtAction`). "
            "Użyj `[ApiController]`, `[FromBody]`, wstrzykiwania serwisu i async/await.\n"
            "Zwróć tylko kod w ```csharp."
        ),
        max_tokens=1650, kind="cs",
        evaluator=_asp_controller,
        solution="""
[ApiController]
[Route("api/tasks")]
public class TasksController : ControllerBase
{
    private readonly ITaskService _service;
    public TasksController(ITaskService service) => _service = service;

    [HttpGet]
    public async Task<ActionResult<List<TaskDto>>> GetAll(CancellationToken ct)
        => Ok(await _service.GetAllAsync(ct));

    [HttpGet("{id:int}")]
    public async Task<ActionResult<TaskDto>> GetById(int id, CancellationToken ct)
    {
        var task = await _service.GetAsync(id, ct);
        return task is null ? NotFound() : Ok(task);
    }

    [HttpPost]
    public async Task<ActionResult<TaskDto>> Create([FromBody] CreateTaskDto dto, CancellationToken ct)
    {
        var created = await _service.CreateAsync(dto, ct);
        return CreatedAtAction(nameof(GetById), new { id = created.Id }, created);
    }
}
""",
        expect="""
[ApiController]
[Route("api/tasks")]
public class TasksController : ControllerBase
{
    private readonly ITaskService _service;
    public TasksController(ITaskService service) => _service = service;

    [HttpGet]
    public async Task<ActionResult<List<TaskDto>>> GetAll(CancellationToken ct)
        => Ok(await _service.GetAllAsync(ct));

    [HttpGet("{id:int}")]
    public async Task<ActionResult<TaskDto>> GetById(int id, CancellationToken ct)
    {
        var task = await _service.GetAsync(id, ct);
        return task is null ? NotFound() : Ok(task);
    }

    [HttpPost]
    public async Task<ActionResult<TaskDto>> Create([FromBody] CreateTaskDto dto, CancellationToken ct)
    {
        var created = await _service.CreateAsync(dto, ct);
        return CreatedAtAction(nameof(GetById), new { id = created.Id }, created);
    }
}
""",
    )
]


def fill() -> None:
    register(_T)
