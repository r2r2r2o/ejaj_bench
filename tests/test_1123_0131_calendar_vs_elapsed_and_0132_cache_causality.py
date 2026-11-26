"""test_1123_0131_calendar_vs_elapsed_and_0132_cache_causality — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0131_calendar_vs_elapsed_and_0132_cache_causality():
    from datetime import datetime, timedelta, timezone
    from zoneinfo import ZoneInfo
    zone = ZoneInfo('Europe/Warsaw')
    start = datetime(2025, 3, 15, 12, tzinfo=zone)
    calendar = start + timedelta(days=30)
    elapsed = (start.astimezone(timezone.utc) + timedelta(hours=720)).astimezone(zone)
    assert calendar.hour == 12 and elapsed.hour == 13
    expiry = get_task('kod-v-strefy-czasowe-dst')
    assert '30 dni kalendarzowych' in expiry.solution and '720 godzin' in expiry.solution
    assert _evaluate(expiry, expiry.solution)[0] == 1
    cache = get_task('kod-u-klucz-a-czas')
    assert 'nie dowodzi różnych wyników' in cache.solution
    assert _evaluate(cache, cache.solution)[0] == 1

