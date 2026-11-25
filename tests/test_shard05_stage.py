from localbench.quality import _evaluate
from localbench.tasks import get_task


def test_shard05_context():
    t = get_task('llm-kontekst-okno')
    bad = 'Przekroczony limit: 9000 tokenów nie zmieści się w 8192. Rozwiązanie 1: streszcz prompt o jeden token. Rozwiązanie 2: włącz streaming, aby pozostałe 8999 tokenów zmieściły się naraz.'
    assert _evaluate(t, bad)[0] < 2/3
    assert _evaluate(t, t.solution)[0] == 1
    assert _evaluate(t, t.solution + ' Streaming nie zwiększa okna kontekstu.')[0] == 1
    assert _evaluate(t, t.prompt)[0] < .5


def test_shard05_lora():
    t = get_task('llm-lora')
    bad = 'LoRA dodaje niskorzędowe macierze A i B o rangi r=16, zamraża adaptery, a trenuje wszystkie bazowe wagi. QLoRA kwantyzuje bazę do 4 bitów NF4. W LoRA trenowane jest 100% parametrów bazowych, a nie mniej niż 1%.'
    assert _evaluate(t, bad)[0] < 2/3
    assert _evaluate(t, t.solution)[0] == 1
    assert _evaluate(t, t.solution + ' Nie trenuje bazowych wag.')[0] == 1
    assert _evaluate(t, t.prompt)[0] < .5


def test_shard05_cosine():
    t = get_task('llm-embeddingi')
    bad = 'Embeddingi to wektory reprezentujące znaczenie tekstu; podobieństwo semantyczne mierzy się cosine, bo kierunek wektora niesie znaczenie, a długość bywa artefaktem (cosine jest niewrażliwe na skalę).'
    assert _evaluate(t, bad)[0] < 2/3
    assert _evaluate(t, bad + ' cos(a,b) = (a·b) / (||a||·||a||).')[0] < 2/3
    assert _evaluate(t, t.solution)[0] == 1
    assert _evaluate(t, bad + ' cos(a,b)=<a,b>/(||a||*||b||).')[0] == 1
    assert _evaluate(t, t.prompt)[0] < .5


def test_shard05_llama3():
    t = get_task('llm-mit-apache')
    bad = 'Apache 2.0 jest permisywna i zawiera grant patentowy; Llama Community License wymaga osobnej umowy z Meta po przekroczeniu 100 mln aktywnych użytkowników miesięcznie oraz wymaga oznaczenia produktu i ogranicza używanie nazwy.'
    assert _evaluate(t, bad)[0] < 2/3
    assert _evaluate(t, t.solution)[0] == 1
    assert _evaluate(t, t.solution + ' Próg nie wynosi 100 mln.')[0] == 1
    assert _evaluate(t, t.prompt)[0] < .5
