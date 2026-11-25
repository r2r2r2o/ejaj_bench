"""Regresja F0480: json-h-duplikaty-kluczy — marki parserów nie wymagane.

Pełna odpowiedź (typowe zachowanie + caveat + prewencja) bez nazw
konkretnych API dostawała 0.5/0 (FN), bo dwie grupy wymagały literalnie
json.loads i JSON.parse. Nowy punktuje zachowanie, caveat i regułę.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("json-h-duplikaty-kluczy")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_pelna_bez_marek_przechodzi():
    odp = ("Typowy parser zatrzyma tylko jedną wartość — zwykle wygrywa ostatni duplikat. "
           "To nie jest gwarantowane przez specyfikację: różne implementacje dają różne wyniki, "
           "co zabija interoperacyjność. Duplikatów nie wolno produkować, a przy odbiorze "
           "trzeba je wykrywać i odrzucać dokument.")
    assert _evaluate(TASK, odp)[0] == 1.0


def test_bez_caveatu_nie_przechodzi():
    odp = "Typowy parser zatrzymuje jedną wartość — zwykle wygrywa ostatni duplikat."
    assert _evaluate(TASK, odp)[0] < 2 / 3
