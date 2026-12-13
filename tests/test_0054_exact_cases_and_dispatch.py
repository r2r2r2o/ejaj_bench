"""test_0054_exact_cases_and_dispatch — wyodrębnione z tests/test_audit_en_grammar.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import importlib.util
from pathlib import Path

p=Path(__file__).resolve().parents[1]/'localbench/tasks/_internal/english_review.py'


s=importlib.util.spec_from_file_location('localbench.tasks._f0262_probe',p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)


s=importlib.util.spec_from_file_location('localbench.tasks._f0262_probe',p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)


s=importlib.util.spec_from_file_location('localbench.tasks._f0262_probe',p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)


def test_exact_cases_and_dispatch():
 t=get_task('en-grammar-tense');old=t.evaluator
 good=['She went to the store yesterday.\nRule: Use the past simple for a completed action at a specified past time such as yesterday.',
       'She went to the store yesterday.\nRule: The simple past is used with a definite time in the past.']
 bad=['She has gone to the store yesterday.\nRule: Use the present perfect with yesterday.',
      'She went today.\nRule: Do not use the past simple with yesterday.']
 # Poprawione zdanie i reguła są niezależnymi wymaganiami polecenia: po 0,5.
 half=['She went to the store yesterday.', 'Rule: past simple yesterday',
       'She went to the store yesterday.\nRule: Do not use the past simple with yesterday.']
 try:
  t.evaluator=m.tense
  for x in good: assert _evaluate(t,x)[0]==1,(x,_evaluate(t,x))
  for x in bad: assert _evaluate(t,x)[0]==0,(x,_evaluate(t,x))
  for x in half: assert _evaluate(t,x)[0]==0.5,(x,_evaluate(t,x))
  assert _evaluate(t,t.prompt)[0]==0
 finally:t.evaluator=old

