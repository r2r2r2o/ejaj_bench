"""test_1569_async_lock_is_not_released_by_await — wyodrębnione z tests/test_shard08_reference_semantics.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import asyncio

def test_async_lock_is_not_released_by_await():
 async def scenario():
  lock=asyncio.Lock();events=[];held=asyncio.Event()
  async def first():
   async with lock:
    events.append('first acquired');held.set();await asyncio.sleep(.02);events.append('first released')
  async def second():
   await held.wait();events.append('second attempted')
   async with lock:events.append('second acquired')
  await asyncio.gather(first(),second());return events
 e=asyncio.run(scenario());assert e.index('second attempted')<e.index('first released')<e.index('second acquired')

