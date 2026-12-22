# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=tf-module-inputs
# verifier_kind=exec
# execution_requirement=always
# capability_group=infra_chmura_devops
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=kod
# === TASK-SPEC-V3 END ===
"""tf-module-inputs — Terraform: moduł i walidacja zmiennej

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import json

def _tf_env_scisla_lista(text: str, _r: str = "") -> tuple[float, str]:
    """F0396: sprawdza drzewo HCL, bez wykonania konfiguracji Terraform."""
    import hcl2
    from lark import Tree, UnexpectedInput

    from localbench.util import extract_code

    code = (extract_code(text, ("hcl", "terraform", "tf")) or text).strip() + "\n"
    try:
        ast = hcl2.parses(code)
    except UnexpectedInput:
        return 0.0, "niepoprawna składnia HCL"

    def parts(node):
        return [part for part in node.children
                if isinstance(part, Tree) and part.data != "new_line_or_comment"]

    def single(node, rule):
        children = parts(node)
        return children[0] if len(children) == 1 and children[0].data == rule else None

    def expression(node):
        while node is not None and node.data == "expr_term" and len(parts(node)) == 1:
            node = parts(node)[0]
        return node

    def atom(node):
        if node is not None and node.data == "identifier" and len(node.children) == 1:
            return str(node.children[0])
        return None

    def literal(node):
        if node is None or node.data != "string":
            return None
        chunks = parts(node)
        if any(chunk.data != "string_part" or len(chunk.children) != 1 or parts(chunk)
               for chunk in chunks):
            return None  # bez interpolacji i dyrektyw szablonów
        raw = "".join(str(chunk.children[0]) for chunk in chunks)
        try:
            return json.loads('"' + raw + '"')
        except ValueError:
            return None

    def block_bodies(body, kind, label=None):
        prefix = [kind] if label is None else [kind, label]
        for block in parts(body):
            if block.data == "block":
                *labels, inner = parts(block)
                if [atom(node) or literal(node) for node in labels] == prefix:
                    yield inner

    def attributes(body):
        pairs = [(atom(name), expression(value)) for node in parts(body)
                 if node.data == "attribute" for name, value in (parts(node),)]
        result = dict(pairs)
        return result if len(result) == len(pairs) else {}

    root = single(ast, "body")
    variables = list(block_bodies(root, "variable", "environment")) if root is not None else []
    if len(variables) != 1:
        return 0.0, 'wymagana jedna definicja variable "environment"'
    variable = attributes(variables[0])
    validations = list(block_bodies(variables[0], "validation"))
    if atom(variable.get("type")) != "string" or len(validations) != 1:
        return 0.0, "wymagany typ string i jeden blok validation"
    validation = attributes(validations[0])
    condition = validation.get("condition")
    expected_form = "condition musi być contains([lista], var.environment)"
    if condition is None or condition.data != "function_call":
        return 0.0, expected_form
    call = parts(condition)
    if len(call) != 2 or atom(call[0]) != "contains" or call[1].data != "arguments":
        return 0.0, expected_form
    arguments = call[1]
    args = parts(arguments)
    if len(args) != 2:
        return 0.0, expected_form
    # HCL2 pomija w AST token rozwinięcia argumentów; sprawdzamy jego pozycję.
    if code[args[1].meta.end_pos:arguments.meta.end_pos].lstrip().startswith("..."):
        return 0.0, expected_form
    items, reference = map(expression, args)
    if (items is None or items.data != "tuple" or reference is None
            or reference.data != "get_attr_expr_term"):
        return 0.0, expected_form
    obj, attr = parts(reference)
    if atom(expression(obj)) != "var" or atom(single(attr, "identifier")) != "environment":
        return 0.0, expected_form

    allowed = {"dev", "staging", "prod"}
    actual = {literal(expression(item)) for item in parts(items)}
    if actual - allowed:
        return 0.0, "lista zawiera wartości spoza dev, staging, prod lub wyrażenia nieliteralne"
    if not actual:
        return 0.0, "lista dozwolonych wartości jest pusta"
    if actual != allowed:
        return 0.5, f"brak wartości: {', '.join(sorted(allowed - actual))}"
    message = validation.get("error_message")
    # Komunikat może zawierać interpolację, np. ${var.environment}.
    interpolated = message is not None and message.data == "string" and any(
        chunk.data != "string_part" or parts(chunk) for chunk in parts(message))
    if not (literal(variable.get("description")) or "").strip() or not (
            interpolated or (literal(message) or "").strip()):
        return 0.5, "wymagane niepuste description i error_message"
    return 1.0, "dokładny zestaw dev, staging, prod"

_T: list[Task] = [
    Task(
        key="tf-module-inputs", domain="terraform", level=2, lang="pl",
        title="Terraform: moduł i walidacja zmiennej",
        prompt=(
            "Napisz definicję `variable \"environment\"` typu `string` z opisem i jednym blokiem `validation`. "
            "Warunek ma mieć postać `contains([…], var.environment)` z literalną listą dopuszczającą "
            "dokładnie `dev`, `staging`, `prod` w dowolnej kolejności. Dodaj `error_message`.\n"
            "Zwróć tylko kod HCL w ```hcl."
        ),
        max_tokens=500, kind="tf",
        evaluator=_tf_env_scisla_lista,
        solution="""
variable "environment" {
  type        = string
  description = "Środowisko wdrożenia"
  validation {
    condition     = contains(["dev", "staging", "prod"], var.environment)
    error_message = "Dozwolone wartości: dev, staging, prod."
  }
}
""",
        expect="""
variable "environment" {
  type        = string
  description = "Środowisko wdrożenia"
  validation {
    condition     = contains(["dev", "staging", "prod"], var.environment)
    error_message = "Dozwolone wartości: dev, staging, prod."
  }
}
""",
    )
]


def fill() -> None:
    register(_T)
