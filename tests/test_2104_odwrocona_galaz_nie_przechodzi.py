"""test_2104_odwrocona_galaz_nie_przechodzi — wyodrębnione z tests/test_shard10_f0507_controller_branch.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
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


def test_odwrocona_galaz_nie_przechodzi():
    assert _evaluate(TASK, REVERSED)[0] < 2 / 3

