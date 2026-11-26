"""test_0063_alternatives — wyodrębnione z tests/test_audit_fiz_alternatives.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_alternatives():
    good={
      'fiz-u-rakieta-relatywistyczna':'Prędkość asymptotycznie dąży do c. Dla stałego przyspieszenia własnego a rapidity rośnie liniowo z czasem własnym: eta=a*tau/c, v=c*tanh(eta). Czas Ziemi jest dłuższy wskutek dylatacji i wynosi t=(c/a)*sinh(eta).',
      'fiz-h-kwh-to-nie-kw':'Pomylił moc z energią: kilowatogodzina jest jednostką energii. Mnożenie 2 kW przez 3 h daje 6 kWh; kW opisuje moc, nie energię.',
      'fiz-u-dzwignia-i-praca':'Dźwignia idealna: siła 10 razy mniejsza, droga 10 razy większa, praca taka sama. Zysk siły jest równoważony dłuższą drogą; ciężaru ani przemieszczenia liczbowo nie podano.',
      'fiz-v-wez-ogrodowy':'Przy ustalonym nieściśliwym przepływie Q=A*v: mniejszy przekrój daje większą prędkość w zwężeniu. Równanie Bernoulliego przy tej samej wysokości wiąże jej wzrost ze spadkiem ciśnienia statycznego. Stałe ciśnienie zasilania nie oznacza stałego Q między dwoma ustawieniami wylotu.',
      'fiz-u-prad-staly-a-ogniwo':'Prąd I=E/(R+r), więc dla malejącego R rośnie natężenie i moc wewnętrzna P=I²·r. Moc na obciążeniu E²R/(R+r)² jest największa, gdy opór zewnętrzny jest równy r.',
      'ds-u-wspolbieznosc-struktur':'Zastosuj mutex obejmujący całą operację na strukturze; krótki odcinek krytyczny ogranicza rywalizację, ale pod obciążeniem grozi kontencja. Alternatywnie jeden właściciel obsługuje komunikaty w kolejce: nie ma równoczesnych mutacji, za to pojawia się opóźnienie kolejki.',
    }
    for k,answer in good.items():
        t=get_task(k)
        assert _evaluate(t,answer)[0]==1,(k,_evaluate(t,answer))
        assert _evaluate(t,t.solution)[0]==1,(k,_evaluate(t,t.solution))
        assert _evaluate(t,t.prompt)[0]<.5,(k,_evaluate(t,t.prompt))

    bad={
      'fiz-u-rakieta-relatywistyczna':'Prędkość asymptotycznie dąży do c. Rapidity eta=a*tau/c rośnie liniowo z czasem własnym; v=c/tanh(eta).',
      'fiz-u-dzwignia-i-praca':'Dźwignia idealna: siła 10 razy większa, droga 10 razy większa, praca taka sama.',
      'fiz-v-wez-ogrodowy':'Mniejszy przekrój zwiększa prędkość, Bernoulli oznacza, że ciśnienie w zwężeniu rośnie.',
      'fiz-u-prad-staly-a-ogniwo':'Prąd maleje, natężenie maleje, opór wewnętrzny P=I²r, maksymalna moc gdy R jest równy r.',
      'fiz-h-kwh-to-nie-kw':'Pomylił moc z energią, 2 kW przez 3 h daje 7 kWh.',
    }
    for k,answer in bad.items():
        assert _evaluate(get_task(k),answer)[0]<2/3,(k,_evaluate(get_task(k),answer))

