"""Ograniczone regresje napraw wzorców i znanych kontrprzykładów shardu 08."""
import asyncio,sqlite3,subprocess,struct,xml.etree.ElementTree as ET
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench.scoring import PASS_THRESHOLD
from localbench.tasks._shard08_references import REFERENCES
from localbench.tasks._shard08_semantic import RUBRICS

@pytest.mark.parametrize('key',sorted(set(REFERENCES)|set(RUBRICS)))
def test_active_reference_scores_full_on_changed_text_evaluator(key):
 t=get_task(key)
 if t.kind!='text' or t.test_code or getattr(t.evaluator,'requires_exec',False):pytest.skip('osobny test workera')
 assert _evaluate(t,t.solution or t.expect)[0]==1

@pytest.mark.parametrize('key,wrong',[
 ('prog-baza-danych','N+1 rozwiązuje JOIN. READ COMMITTED dopuszcza brudny odczyt i fantom; nie da się wyeliminować powtarzalnego odczytu.'),
 ('prog-testowanie','HTTP nie należy testować jednostkowo. Test jednostkowy w izolacji, test integracyjny sprawdza sieci przez mock.'),
 ('prog-h-lock-po-await','await zwalnia blokadę, jednak współdzielona lock nadal chroni. Sekcja odczyt aktualizacja kod.'),
 ('mac-v-wektory-wlasne-macierzy-osobliwej','Wyznacznik 0 oznacza wartości własne 0 i 4. Dla 0 wektor (2,1), a dla 4 wektor (-2,1). To nie brak wartości własnych.'),
])
def test_explicit_wrong_claim_stays_below_pass_threshold(key,wrong):
 assert _evaluate(get_task(key),wrong)[0] < PASS_THRESHOLD


def test_positional_formats_and_steps():
 t=get_task('prog-big-o')
 assert _evaluate(t,'1) binarne O(log n), 2) insert O(n), 3) dict średnio O(1), najgorszy przypadek O(n)')[0]==1
 t=get_task('mat-mnozenie')
 assert _evaluate(t,'A·B = [[1*5+2*7,1*6+2*8],[3*5+4*7,3*6+4*8]] = [[19,22],[43,50]]')[0]==1


def test_ps_comments_are_not_executable_requirements():
 t=get_task('pwsh-procesy')
 answer='Get-Process | Sort-Object WS -Descending | Select-Object Name; # -First 5 / 1MB'
 assert _evaluate(t,answer)[0]<1


def test_vb_declarative_does_not_require_addhandler_and_original_values():
 vb='Pole WithEvents btn, metoda Handles btn.Click. W C# odpowiednik btn.Click += Handler; AddHandler jest opcjonalny.'
 assert _evaluate(get_task('vb-procedury-zdarzenia'),vb.replace(' AddHandler jest opcjonalny.',''))[0]==1
 orm='Porównaj pierwotną wartość pola w warunku WHERE przy aktualizacji. Zero wierszy to konflikt, odśwież dane i pozwól scalić.'
 assert _evaluate(get_task('orm-u-wspolbieznosc-optymistyczna'),orm)[0]==1


def test_write_error_preference_can_prevent_exit_and_comment_tokens_do_not_count():
 t=get_task('pwsh-erroraction')
 unsafe="$ErrorActionPreference = 'Stop'\ntry { Get-Item missing } catch { Write-Error $_.Exception.Message; exit 1 } finally { Write-Verbose 'cleanup' }"
 assert _evaluate(t,unsafe)[0]<1
 assert _evaluate(t,t.solution)[0]==1


def test_rounding_alias_and_list_removal_contradiction():
 t=get_task('wiedza-u-pierwiastek')
 wrong=t.solution.replace('3,2 × 10^7','3,1 × 10^7')
 assert _evaluate(t,wrong)[0] < PASS_THRESHOLD
 t=get_task('prog-h-usuwanie-z-listy-w-petli')
 wrong='Lista [2, 4, 6] daje pustą listę, [2, 4, 5] daje [4, 5]. Iterator zachowuje indeks, element przesuwa się po remove, zostaje pominięty. Poprawka to nowa lista: return [x for x in xs if x % 2 != 0].'
 assert _evaluate(t,wrong)[0] < PASS_THRESHOLD


def test_linear_algebra_independent_oracle():
 np=pytest.importorskip('numpy')
 A=np.array([[2,4],[1,2]])
 assert (A@np.array([-2,1])==0).all()
 assert (A@np.array([2,1])==4*np.array([2,1])).all()
 # A defective Jordan block is not diagonalizable but shares the eigenvector
 # for all positive powers; diagonalizability is not a prerequisite.
 J=np.array([[2,1],[0,2]]);v=np.array([1,0])
 assert (np.linalg.matrix_power(J,5)@v==32*v).all()


def test_sql_flush_is_rolled_back():
 conn=sqlite3.connect(':memory:');conn.execute('create table t (n integer)');conn.commit()
 conn.execute('begin');conn.execute('insert into t values (1)');assert conn.execute('select count(*) from t').fetchone()==(1,)
 conn.rollback();assert conn.execute('select count(*) from t').fetchone()==(0,)


def test_float_dict_signed_zero_and_binary32():
 assert 0.0==-0.0 and hash(0.0)==hash(-0.0) and {0.0:'v'}[-0.0]=='v'
 assert 0.1+0.2!=0.3
 f=lambda x:struct.unpack('f',struct.pack('f',x))[0]
 assert f(f(.1)+f(.2))==f(.3)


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


def test_xml_cdata_and_retained_elements():
 x=ET.fromstring('<x><![CDATA[a < b & c]]></x>');assert x.text=='a < b & c'
 with pytest.raises(ET.ParseError):ET.fromstring('<x><![CDATA[a < b & c]]</x>')
 root=ET.fromstring('<root>'+''.join('<r>1</r>' for _ in range(1000))+'</root>')
 for node in list(root):node.clear()
 assert len(root)==1000
 for node in list(root):root.remove(node)
 assert len(root)==0


def test_bash_pipefail_rightmost_and_exit_trap():
 p=subprocess.run(['bash','--noprofile','--norc','-c',"set -o pipefail; (exit 3) | (exit 7) | true; echo $?"],capture_output=True,text=True)
 assert p.stdout.strip()=='7'
 p=subprocess.run(['bash','--noprofile','--norc','-c',"trap 'echo cleanup; exit 0' EXIT; true"],capture_output=True,text=True)
 assert p.stdout.splitlines()==['cleanup']
