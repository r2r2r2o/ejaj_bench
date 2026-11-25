"""Regresja F0537: dowolny poprawny kontrakt WCF, nie jeden literał.

Grupy efektywne (GRUPY_OCENA): servicecontract + operationcontract + interface.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("wcf-kontrakt")
NEG = (
    "Kontrakt WCF to interfejs (interface) oznaczony [ServiceContract] "
    "z metodami [OperationContract]: [ServiceContract] public interface "
    "IKalkulator { [OperationContract] int Mnoz(int x, int y); }. ServiceContract "
    "opisuje serwis, OperationContract wystawia operacje."
)


def test_f0537_ref_is_1():
    assert _evaluate(TASK, TASK.expect or "")[0] == 1.0


def test_f0537_prompt_capped():
    # Prompt wymienia nazwy atrybutów, ale nie pokazuje kodu: cap 0.5.
    assert _evaluate(TASK, TASK.prompt or "")[0] <= 0.5


def test_f0537_distinct_contract_is_1():
    assert _evaluate(TASK, NEG)[0] == 1.0


def test_f0537_missing_attr_capped():
    assert _evaluate(TASK, "Kontrakt to zwykły interfejs C# bez atrybutów.")[0] <= 0.5
