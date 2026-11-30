# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=cs-linq
# verifier_kind=exec
# execution_requirement=if_cs_compile
# capability_group=kod_natywny_dotnet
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
"""cs-linq — LINQ: średnie i filtrowanie

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re
from localbench.tasks import cs_static, Task, register

def _average_even_static(text: str, reference: str = '') -> tuple[float, str]:
    """Wykrywa typowe jawne filtrowanie nieparzystych; nie wykonuje C#."""
    from localbench.util import extract_code
    body = extract_code(text, ('csharp', 'cs', 'c#')) or (text or '')
    body = re.sub(r'/\*.*?\*/|//[^\n]*', '', body, flags=re.S)
    # Read a balanced Where argument and examine the entire simple predicate,
    # not just its prefix: `x % 2 != 0 ? false : true` is even, not odd.
    # Unknown syntax remains unknown; this is not a C# parser or execution.
    def unparen(expr):
        expr=expr.strip()
        while expr.startswith('(') and expr.endswith(')'):
            depth=0; closes=None
            for i,ch in enumerate(expr):
                if ch=='(': depth+=1
                elif ch==')':
                    depth-=1
                    if depth==0:
                        closes=i; break
            if closes!=len(expr)-1: break
            expr=expr[1:-1].strip()
        return expr
    def where_args(code):
        for m in re.finditer(r'\.Where\s*\(',code,re.I):
            start=m.end(); depth=1
            for j in range(start,len(code)):
                if code[j] in '\"\'': break  # string/char literals: inconclusive
                if code[j]=='(': depth+=1
                elif code[j]==')':
                    depth-=1
                    if depth==0:
                        yield m.start(), code[start:j], j
                        break
    odd=False
    for where_start,arg,where_end in where_args(body):
        # Only the narrow `var name = numbers.Where(...);` form, when the
        # bound name has no other lexical occurrence, is safely ignored as
        # an unused deferred query over the input array. No general C# flow
        # or custom receiver semantics are inferred.
        prefix=body[max(0,where_start-100):where_start]
        unused=re.search(r'\bvar\s+(\w+)\s*=\s*numbers\s*$',prefix)
        if (unused and re.match(r'\s*;',body[where_end+1:])
            and len(re.findall(r'\b'+re.escape(unused.group(1))+r'\b',body))==1):
            continue
        match=re.match(r'^\s*\(?\s*(\w+)\s*\)?\s*=>\s*(.*)$',arg,re.S)
        if not match: continue
        var=re.escape(match.group(1)); expr=unparen(match.group(2))
        odd_atom=(r'(?:\(*\s*'+var+r'\s*%\s*2\s*\)*\s*(?:!=\s*0|==\s*-?1)'
                  r'|0\s*!=\s*\(*\s*'+var+r'\s*%\s*2\s*\)*'
                  r'|\(*\s*'+var+r'\s*&\s*1\s*\)*\s*==\s*1'
                  r'|Math\s*\.\s*Abs\s*\(\s*'+var+r'\s*%\s*2\s*\)\s*==\s*1)')
        even_atom=r'\(*\s*'+var+r'\s*%\s*2\s*\)*\s*==\s*0'
        # Also ignore a single unused Count()/Any() on the input's simple odd
        # predicate. For the ordinary LINQ operations this reads only the int
        # array and has no effect on the returned even-number query. A consumed
        # binding, another receiver, an additional operation, or a compound
        # predicate remains inconclusive. This is not full C# name resolution.
        if (unused and re.fullmatch(odd_atom,expr,re.I)
            and re.match(r'\s*\.\s*(?:Count|Any)\s*\(\s*\)\s*;',body[where_end+1:])
            and len(re.findall(r'\b'+re.escape(unused.group(1))+r'\b',body))==1):
            continue
        if re.fullmatch(odd_atom,expr,re.I): odd=True
        # A top-level leading odd condition conjoined with another condition
        # cannot select an even value. Do not infer this through `||` or `?:`.
        parts=expr.split('&&',1)
        if (len(parts)==2 and parts[1].strip() and '||' not in expr and '?' not in expr
            and re.fullmatch(odd_atom,unparen(parts[0]),re.I)):
            odd=True
        # Negating the direct even predicate with a constant ternary is odd.
        if re.fullmatch(even_atom+r'\s*\?\s*false\s*:\s*true',expr,re.I): odd=True
    if odd:
        return 0.0, 'filtr Where wybiera liczby nieparzyste, nie parzyste'
    # A simple block-bodied method with exactly one return of literal zero
    # cannot return a nonzero average. Inspect only its own balanced braces;
    # methods with strings or richer control flow are left inconclusive.
    signature=re.search(r'\bAverageEven\s*\(\s*int\s*\[\s*\]\s+\w+\s*\)\s*\{',body)
    if signature:
        depth=1; begin=signature.end(); end=None
        for j in range(begin,len(body)):
            if body[j] in '\"\'': break
            if body[j]=='{': depth+=1
            elif body[j]=='}':
                depth-=1
                if depth==0: end=j; break
        if end is not None:
            method=body[begin:end]
            if (len(re.findall(r'\breturn\b',method))==1 and
                re.search(r'\breturn\s+0(?:\.0+)?[dD]?\s*;',method)):
                return 0.0, 'metoda zwraca wyłącznie stałe zero, nie średnią'
    return cs_static(
        required=[r"\bAverage\s*\(", r"=>", r"\bWhere\s*\("],
        required_any=[r"\bAny\s*\(", r"Count\s*\(", r"DefaultIfEmpty\s*\(", r"\?\.", r"AverageOrDefault", r"\.Length"],
    )(text, reference)

CS_ONLY = "Zwróć tylko kod C# w bloku ```csharp, bez wyjaśnień."

_T: list[Task] = [
    Task(
        key="cs-linq", domain="csharp", level=2, lang="pl",
        title="LINQ: średnie i filtrowanie",
        prompt=(
            "Napisz metodę `double AverageEven(int[] numbers)`, która zwraca średnią liczb parzystych, "
            "używając LINQ. Dla braku liczb parzystych zwróć 0.\n" + CS_ONLY
        ),
        max_tokens=600, kind="cs",
        evaluator=_average_even_static,
        solution="""
public static double AverageEven(int[] numbers)
{
    var evens = numbers.Where(n => n % 2 == 0).ToArray();
    return evens.Length == 0 ? 0 : evens.Average();
}
""",
        expect="""
public static double AverageEven(int[] numbers)
{
    var evens = numbers.Where(n => n % 2 == 0).ToArray();
    return evens.Length == 0 ? 0 : evens.Average();
}
""",
    )
]


def fill() -> None:
    register(_T)
