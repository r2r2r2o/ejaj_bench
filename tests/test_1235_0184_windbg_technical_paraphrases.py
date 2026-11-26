"""test_1235_0184_windbg_technical_paraphrases — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0184_windbg_technical_paraphrases():
    cases = [
        ('windbg-callstack', 'Stos wypiszę poleceniem kb albo kv. Bez pasujących PDB część nazw, linii i danych typów pozostanie niedostępna; mogę widzieć adresy z przesunięciami. Dla serwera Microsoftu wykonam .symfix C:\\symbols; .reload /f.', 'Stos wypiszę poleceniem kb. Bez PDB nazwy są niedostępne.'),
        ('windbg-access-violation', 'Najpierw !analyze -v, aby odczytać kod błędu i kontekst awarii. Potem .exr -1 oraz .ecxr, aby ustawić kontekst wyjątku, i k dla łańcucha wywołań. Odczytam instrukcję pod adresem IP i rejestry, sprawdzę adres odczytu/zapisu oraz czy dereferencjonowany wskaźnik ma wartość null albo bliską zeru. Trzeba też wykluczyć uszkodzenie pamięci i use-after-free.', '!analyze -v i k, sprawdzam rejestry.'),
        ('windbg-pulapka-symbole', 'PDB wiąże adresy instrukcji z nazwami, liniami źródeł i typami danych. Bez zgodnego pliku część ramek widzimy jako moduł+offset, a automatyczna diagnoza może być błędna; dokładne odwijanie i interpretacja stosu są ograniczone. Sprawdzę dopasowanie kompilacji, ustawię .sympath lub .symfix, następnie .reload /f.', 'Debugowanie bez PDB jest mylące.'),
    ]
    for key, good, bad in cases:
        task = get_task(key)
        assert _evaluate(task, good)[0] == 1
        assert _evaluate(task, task.solution)[0] == 1
        assert _evaluate(task, bad)[0] < 1
        assert _evaluate(task, task.prompt)[0] < .5

