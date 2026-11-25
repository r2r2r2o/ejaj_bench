"""Regresja F0507: asp-controller — gałąź null prowadzi do NotFound.

Odwrócony warunek (NotFound dla istniejącego wpisu) dawał 1.0 przy
wszystkich cue strukturalnych. Parowanie null→NotFound twarde.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("asp-controller")
REVERSED = """```csharp
[ApiController]
[Route("api/tasks")]
public class TasksController : ControllerBase
{
    private readonly ITaskService _service;
    public TasksController(ITaskService service) => _service = service;
    [HttpGet]
    public async Task<ActionResult<List<TaskDto>>> GetAll(CancellationToken ct) => Ok(await _service.GetAllAsync(ct));
    [HttpGet("{id:int}")]
    public async Task<ActionResult<TaskDto>> GetById(int id, CancellationToken ct)
    {
        var task = await _service.GetAsync(id, ct);
        return task is not null ? NotFound() : Ok(task);
    }
    [HttpPost]
    public async Task<ActionResult<TaskDto>> Create([FromBody] CreateTaskDto dto, CancellationToken ct)
    {
        var created = await _service.CreateAsync(dto, ct);
        return CreatedAtAction(nameof(GetById), new { id = created.Id }, created);
    }
}
```"""


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_odwrocona_galaz_nie_przechodzi():
    assert _evaluate(TASK, REVERSED)[0] < 2 / 3


def test_wariant_if_przechodzi():
    odp = TASK.solution.replace("return task is null ? NotFound() : Ok(task);",
                                "if (task is null) return NotFound(); return Ok(task);")
    assert _evaluate(TASK, odp)[0] == 1.0
