"""Dodatkowe, zmienne dane F0011 dla czterech zadań Python shardu 08.

Fragmenty są test_code RPC: asercje i oracle są wykonywane przez zaufany
proces rodzica, a kod kandydata pracuje w izolowanym dziecku. To skończone
sondy, nie dowód poprawności dla wszystkich danych.
"""
EXTRA={
 'clean-bledy':r'''
def _shard08_config_dynamic():
    import secrets, sys
    assert 'ConfigError' in globals(), 'brak własnego wyjątku'
    assert issubclass(ConfigError,Exception)
    valid='shard08-valid-config.txt'; broken=sys.executable
    missing='missing-'+secrets.token_hex(8)+'.txt'
    content='zażółć się\n'
    # Wspólny, tylko-do-odczytu runtime workera: binarny interpreter jest
    # niepoprawnym UTF-8. Bez tworzenia plików przez rodzica w zmiennym cwd.
    with open(broken,'rb') as f: sample=f.read(4096)
    try: sample.decode('utf-8')
    except UnicodeDecodeError: bad_paths=(missing,broken)
    else: bad_paths=(missing,)  # w nietypowym runtime nie udajemy testu UTF-8
    assert read_config(valid)==content
    for path in bad_paths:
        _rpc_logging_start()
        try:read_config(path)
        except ConfigError as exc:assert path in str(exc), 'brak konkretnej ścieżki'
        else:assert False, 'brak ConfigError'
        events=_rpc_logging_read()
        assert any(level>=40 and path in message for level,message in events), 'brak logu ERROR ze ścieżką'
    for path in ('',None,7,[],True):
        try:read_config(path)
        except ValueError:pass
        else:assert False, 'niepoprawna ścieżka musi zgłosić ValueError'
_shard08_config_dynamic()
''',
 'clean-refactor':r'''
def _shard08_refactor_dynamic():
    import secrets
    assert 'double_above' in globals() and callable(double_above)
    assert double_above([], 0) is None
    assert double_above([{'v':1}],2) is None
    assert double_above([{'v':5},{'v':6},{'v':5}],5)==[12]
    invalid=[('not-a-list',1), ([{}],1), ([{'v':True}],1),
             ([{'v':'bad'}],1), ([2],1), ([], True), (None, 'bad'),
             ([{'v':-2.0}, {}], 10.0)]
    for items, threshold in invalid:
        try: double_above(items,threshold)
        except ValueError: pass
        else: assert False, 'niepoprawne dane muszą zgłosić ValueError'
    kept=_rpc_keep_list([{'v':3},{'v':1}])
    assert double_above(kept,1)==[6]
    assert kept==[{'v':3},{'v':1}], 'funkcja zmieniła wejście'
    assert double_above([{'v': 2.75}, {'v': -1}, {'v': -0.5}, {'v': 2.75}], -1.0) == [5.5, -1.0, 5.5]
    for _ in range(12):
        values=[secrets.randbelow(101)-50 for _ in range(8)]
        threshold=secrets.randbelow(101)-50
        expected=[v*2 for v in values if v>threshold] or None
        assert double_above([{'v':v} for v in values],threshold)==expected
_shard08_refactor_dynamic()
''',
 'solid-ocp':r'''
def _shard08_ocp_dynamic():
    import secrets
    assert 'add_strategy' in globals(), 'brak funkcji add_strategy'
    assert callable(add_strategy), 'add_strategy nie jest funkcją'
    for factor in (0.5, 0.25, 0.75):
        name = 'student_' + secrets.token_hex(8)
        # RPC przekazuje proste lambdy jako dane do dziecka.
        if factor == 0.5: add_strategy(name, lambda amount: amount * 0.5)
        elif factor == 0.25: add_strategy(name, lambda amount: amount * 0.25)
        else: add_strategy(name, lambda amount: amount * 0.75)
        value = secrets.randbelow(4000) + 1
        assert discount_for(name, value) == value * factor
    unknown = 'unknown_' + secrets.token_hex(8)
    assert discount_for(unknown, 123) == 123
    # karta 192: mnożnik 0.9 bez zaokrąglania i vip jako zwykła strategia w rejestrze
    assert abs(discount_for('vip', 105) - 94.5) < 1e-9
    add_strategy('vip', lambda amount: amount * 0.5)
    assert discount_for('vip', 300) == 150
_shard08_ocp_dynamic()
''',
 'mat-det-kod':r'''
def _shard08_det_dynamic():
    import itertools, secrets
    def oracle(a):
        n=len(a); total=0
        for p in itertools.permutations(range(n)):
            inversions=sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))
            product=1
            for i,j in enumerate(p): product*=a[i][j]
            total+=(-1 if inversions % 2 else 1)*product
        return total
    for n in (1,2,3,4,5):
        for _ in range(4):
            a=[[secrets.randbelow(15)-7 for j in range(n)] for i in range(n)]
            assert det(a)==oracle(a), 'niepoprawny losowy wyznacznik'
    for n in (3,4,5,6):
        d=[secrets.randbelow(7)-3 for _ in range(n)]
        a=[[d[i] if i==j else 0 for j in range(n)] for i in range(n)]
        p=1
        for x in d:p*=x
        assert det(a)==p, 'niepoprawna macierz diagonalna'
    # karta 197: macierz liczb, także niecałkowitych, i zero na przekątnej
    assert det([[1.5]]) == 1.5, 'niepoprawny wyznacznik 1x1 z liczbą niecałkowitą'
    assert abs(det([[0.5, 1.5], [2, 4]]) - (-1.0)) < 1e-9, 'niepoprawny wyznacznik liczb niecałkowitych'
    assert abs(det([[0.5, 0, 1], [0, 2, 0], [1, 0, 0.5]]) - (-1.5)) < 1e-9, 'niepoprawny wyznacznik 3x3 liczb niecałkowitych'
    assert det([[0, 2, 1], [1, 0, 3], [2, 1, 0]]) == 13, 'zero na przekątnej'
_shard08_det_dynamic()
''',
 'mat-mnozenie-kod':r'''
def _shard08_matmul_dynamic():
    import secrets
    dimensions=[(1,1,1),(1,3,2),(2,1,4),(3,2,1),(2,3,4),(4,4,3)]
    for n,k,m in dimensions:
        for _ in range(4):
            a=[[secrets.randbelow(21)-10 for _ in range(k)] for _ in range(n)]
            b=[[secrets.randbelow(21)-10 for _ in range(m)] for _ in range(k)]
            expected=[]
            for row in a:
                out=[]
                for col in zip(*b):out.append(sum(x*y for x,y in zip(row,col)))
                expected.append(out)
            assert matmul(a,b)==expected, 'niepoprawny losowy iloczyn'
    # karta 232: macierze liczb niecałkowitych
    product = matmul([[0.5, 1.5]], [[2], [0.25]])
    assert len(product) == 1 and len(product[0]) == 1 and abs(product[0][0] - 1.375) < 1e-9, product
_shard08_matmul_dynamic()
''',
 'xml-parse':r'''
def _shard08_xml_dynamic():
    import secrets
    for _ in range(8):
        token=secrets.token_hex(6)
        a='A'+token; b='B'+token; c='C'+token
        xml=('<library><book genre="scifi"><title>'+a+'</title><year>1960</year></book>'
             '<book genre="fantasy"><title>wrong</title><year>2024</year></book>'
             '<book genre="scifi"><title>'+b+'</title><year>1961</year></book>'
             '<group><book genre="scifi"><title>nested</title><year>2001</year></book></group>'
             '<book genre="scifi"><title>'+c+'</title><year>2020</year></book></library>')
        assert scifi_titles(xml)==[b,c], 'kolejność, granica roku lub bezpośrednie dzieci'
    assert scifi_titles('<library/>') == []
    order = ''.join(f'<book genre="scifi"><title>{t}</title><year>{y}</year></book>' for t, y in (('Zet', 1990), ('Alfa', 1961), ('Mars', 2001)))
    assert scifi_titles('<library>' + order + '</library>') == ['Zet', 'Alfa', 'Mars'], 'kolejnosc dokumentu'
_shard08_xml_dynamic()
''',
}
