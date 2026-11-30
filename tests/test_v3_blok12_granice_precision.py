"""Granice union nie mogą zawężać zbioru uzupełnień przez round-off float."""
from fractions import Fraction
import math
import random

from localbench.scoring import weight_factor
from localbench.v3.reporter import _completion_bounds_union


def exact_bounds(ra,rb):
    sw=lo=hi=Fraction(0)
    for key in ra.keys() | rb.keys():
        a,b=ra.get(key),rb.get(key)
        row=a if a is not None else b
        w=Fraction.from_float(weight_factor(row['level']))
        av=Fraction.from_float(float(a['score'])) if a else None
        bv=Fraction.from_float(float(b['score'])) if b else None
        if a is not None and b is not None:l=h=av-bv
        elif a is not None:l,h=av-1,av
        else:l,h=-bv,1-bv
        sw+=w;lo+=w*l;hi+=w*h
    return 100*lo/sw,100*hi/sw


def check_outer(ra,rb):
    out=_completion_bounds_union(ra,rb);a,b=exact_bounds(ra,rb)
    # Wynik jest prezentowany z dwoma miejscami dziesiętnymi w pp; interpretacja
    # dziesiętna jego reprezentacji jest tym kontraktem.
    assert Fraction(str(out['dolna']))<=a,(out,a)
    assert Fraction(str(out['gorna']))>=b,(out,b)


def test_single_boundary_rounded_up_in_binary_float():
    s=math.nextafter(.0037,0)
    check_outer({'k':{'key':'k','level':1,'score':s}}, {'k':{'key':'k','level':1,'score':0}})


def test_single_negative_boundary_and_extreme_cases():
    s=math.nextafter(.0037,0)
    check_outer({'k':{'key':'k','level':1,'score':0}}, {'k':{'key':'k','level':1,'score':s}})
    assert _completion_bounds_union({'k':{'level':1,'score':1.0}},{'k':{'level':1,'score':0.0}})['dolna']==100
    assert _completion_bounds_union({'k':{'level':1,'score':0.0}},{'k':{'level':1,'score':1.0}})['gorna']==-100


def test_seeded_boundaries_and_missing_observations():
    rng=random.Random(804910)
    for _ in range(400):
        ra,rb={},{}
        for j in range(rng.randrange(1,12)):
            level=rng.randrange(1,7);k=str(j)
            a=math.nextafter(rng.randrange(1,10000)/10000,rng.choice([0,1]))
            b=math.nextafter(rng.randrange(1,10000)/10000,rng.choice([0,1]))
            typ=rng.randrange(3)
            if typ!=1:ra[k]={'level':level,'score':a}
            if typ!=2:rb[k]={'level':level,'score':b}
        check_outer(ra,rb)
