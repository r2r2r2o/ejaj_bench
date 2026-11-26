"""test_0992_f0059_missionaries_crossing_shortest_path — wyodrębnione z tests/test_main_reference_runtime_replays.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

def test_f0059_missionaries_crossing_shortest_path():
    from collections import deque
    start=(3,3,1);goal=(0,0,0)
    def safe(m,c): return (m==0 or m>=c) and (3-m==0 or 3-m>=3-c)
    q=deque([(start,0)]); seen={start};distance=None
    while q:
        (m,c,boat),d=q.popleft()
        if (m,c,boat)==goal:
            distance=d;break
        for dm in range(3):
            for dc in range(3):
                if not 1<=dm+dc<=2:continue
                factor=-1 if boat else 1
                nm,nc=m+factor*dm,c+factor*dc
                nxt=(nm,nc,1-boat)
                if 0<=nm<=3 and 0<=nc<=3 and safe(nm,nc) and nxt not in seen:
                    seen.add(nxt);q.append((nxt,d+1))
    assert distance==11
    task=get_task('log-planowanie-wiezienie')
    assert 'na którym są misjonarze' in task.prompt
    assert '6 w stronę docelową + 5 powrotów' in task.solution

