"""Ograniczone testy wykonawcze wzorców regex z F0206–F0208."""
from localbench.tasks._internal.ext import rx

CASES = {
    'rx-email': [('jan.kowalski@example.com', True), ('a-b1@x.io', True),
                 ('bez-malpy.example.com', False), ('jan@example', False), ('@example.com', False),
                 ('a+b@example.com', False), ('a_b@example.com', False),
                 ('a b@example.com', False), ('a@example.abcdefg', False),
                 # karta 196: wielkie litery w nazwie, granice TLD 2–6 liter, pusta domena
                 ('Jan.Kowalski@example.com', True), ('jan@example.abcdef', True),
                 ('jan@.com', False), ('jan@example.c0m', False), ('jan@example.c', False)],
    'rx-datetime': [('2026-11-10 02:15', True), ('1999-01-01 23:59', True),
                    ('2026-11-10 00:00', True), ('2026-11-10T02:15', False),
                    ('26-11-10 02:15', False), ('2026-11-10 2:15', False),
                    ('2026-11-10 24:00', False), ('2026-11-10 99:99', False),
                    ('2026-11-10 23:60', False)],
    'rx-slowa-palindrom': [('to to jest', True), ('the the end', True), ('to jest to', False),
                           ('word word!', True), ('abc abcd', False)],
    'rx-ipv4': [('192.168.0.1', True), ('255.255.255.255', True), ('0.0.0.0', True),
                ('256.1.1.1', False), ('1.2.3', False), ('10.0.0.300', False),
                ('259.1.1.1', False), ('1.256.1.1', False), ('1.1.256.1', False), ('1.1.1.256', False)],
    'rx-pulapka-cena': [('1 234,56 zł', True), ('1234,56 zł', True), ('1.234,56 zł', True),
                        ('1234.56 zł', False), ('12 zł', False), ('12 34,56 zł', False),
                        ('1.23,56 zł', False), ('1 2345,56 zł', False)],
}


def evaluator(key):
    base = rx(CASES[key])
    def ev(text, reference=''):
        score, detail = base(text, reference)
        # Wymienione przykłady stanowią obowiązkowe warunki, nie mieszczą się w tolerancji.
        return (score if score == 1 else min(score, .5)), detail
    return ev


def named_groups(text, reference=''):
    """Sprawdza rzeczywiste wartości nazwanych grup w konkretnym logu z treści."""
    import re
    from localbench.util import extract_code
    body = text or ''
    pattern = extract_code(body, ('regex', 're'))
    if not pattern:
        # Referencja historyczna zawiera wzorzec i komentarz po średniku.
        pattern = body.split(';', 1)[0].strip().strip('`')
    else:
        pattern = pattern.strip().splitlines()[0].strip()
    if not pattern or len(pattern) > 500:
        return 0.0, 'brak krótkiego wzorca'
    try:
        m = re.search(pattern, '2026-11-10 ERROR user=jan')
    except (re.error, ValueError):
        return 0.0, 'błędny wzorzec'
    captures = list(m.groupdict().values()) if m else []
    fields = all(v in captures for v in ('2026-11-10', 'ERROR', 'jan'))
    # Sama wzmianka o group( nie dowodzi poprawnego dostępu do istniejącej
    # grupy. Akceptujemy groupdict(), nazwę z wzorca lub poprawny indeks > 0.
    names = set(m.groupdict()) if m else set()
    total = m.re.groups if m else 0
    access = bool(re.search(r'(?i)\bgroupdict\s*\(\s*\)', body))
    for arg in re.findall(r'(?i)\bgroup\s*\(\s*([^(),]+)\s*\)', body):
        arg = arg.strip()
        if re.fullmatch(r'[\"\'][^\"\']+[\"\']',arg):
            access = access or arg[1:-1] in names
        elif arg.isdecimal():
            access = access or 1 <= int(arg) <= total
    for name in re.findall(r'\b\w+\s*\[\s*[\"\']([^\"\']+)[\"\']\s*\]',body):
        access = access or name in names
    return (1.0 if fields and access else 0.0), f'nazwane wartości={fields} | odczyt grup={access}'
