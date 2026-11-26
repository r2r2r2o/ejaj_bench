"""test_0492_fraud_confusion_matrix — wyodrębnione z tests/test_audit_replay_0272_0286.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""


def test_fraud_confusion_matrix():
    tp,fp,fn,tn=100,100,0,9800
    assert (tp+tn)/(tp+fp+fn+tn)==.99
    assert tp/(tp+fn)==1 and tp/(tp+fp)==.5

