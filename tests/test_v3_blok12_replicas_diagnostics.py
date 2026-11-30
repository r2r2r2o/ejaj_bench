"""Diagnostyka A119 nie zmienia parowania, przedziałów ani rankingu."""
import copy
from localbench.v3.replicate_reporter import ReplicateComparisonReporter


def doc(a_ids,b_ids):
    def rows(ids):
        return [{'key':k,'level':1,'replicas':[{'replica_id':i,'score':v} for i,v in zip(ids,values)]}
                for k,values in [('fictional-a',[.1,.9]),('fictional-b',[.2,.8])]]
    return {'models':[{'name':'A','quality':{'tasks':rows(a_ids)}},
                      {'name':'B','quality':{'tasks':rows(b_ids)}}]}


def test_warns_different_json_types_but_keeps_legacy_pairing():
    original=doc([1,2],['1','2']);copy_before=copy.deepcopy(original)
    r=ReplicateComparisonReporter(pairing='paired_id',bootstrap_reps=200,seed=17).aggregate(original)
    assert r['dostepne'] and not r['publishable']
    d=r['diagnostyka_tozsamosci_replik']
    assert d['pary_id']==4 and d['rozne_typy']==4 and d['bool_id']==0 and d['ostrzezenie']
    assert r['ci_decode_only']==[0.,0.]
    assert original==copy_before


def test_boolean_id_warned_even_when_types_match():
    r=ReplicateComparisonReporter(pairing='paired_id',bootstrap_reps=100).aggregate(doc([True,False],[True,False]))
    d=r['diagnostyka_tozsamosci_replik']
    assert d['pary_id']==4 and d['rozne_typy']==0 and d['bool_id']==8 and d['ostrzezenie']


def test_matching_string_id_no_warning_and_no_claim_of_identity():
    r=ReplicateComparisonReporter(pairing='paired_id',bootstrap_reps=100).aggregate(doc(['a','b'],['a','b']))
    d=r['diagnostyka_tozsamosci_replik']
    assert d['pary_id']==4 and d['rozne_typy']==0 and d['bool_id']==0
    assert not d['ostrzezenie'] and 'nie dowodzi' in d['zastrzezenie']


def test_independent_pairing_not_applicable():
    r=ReplicateComparisonReporter(pairing='independent',bootstrap_reps=100).aggregate(doc([1,2],['1','2']))
    d=r['diagnostyka_tozsamosci_replik']
    assert d['status']=='nie_dotyczy' and d['pary_id'] is None and not d['ostrzezenie']


def test_reordered_same_ids_not_wrongly_diagnosed():
    r=ReplicateComparisonReporter(pairing='paired_id',bootstrap_reps=100).aggregate(doc([1,'two'],['two',1]))
    d=r['diagnostyka_tozsamosci_replik']
    assert d['pary_id']==4 and d['rozne_typy']==0 and d['bool_id']==0
