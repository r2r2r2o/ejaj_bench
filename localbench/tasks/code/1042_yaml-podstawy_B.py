# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=yaml-podstawy
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=web_api_formaty
# answer_schema={"max_chars":1000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""yaml-podstawy — YAML: typy i wcięcia (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have
import re

def _yaml_lista_eval(baza) -> "callable":
    """Odczytuje sekcję LISTA bezpiecznym parserem YAML, nie liczy myślników."""
    import re
    import yaml
    from localbench.static_eval import _norm

    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        body = text or ""
        if len(body) > 20000 or any(x in _norm(body) for x in ("nie wiem", "nie mam pewnosci", "trudno powiedziec")):
            return 0.0, "brak odpowiedzi lub zbyt duża odpowiedź"
        marker = re.search(r"(?im)^\s*LISTA\s*:", body)
        if not marker:
            return 0.0, "brak sekcji LISTA"
        fragment = body[marker.start():].strip()
        fragment = re.sub(r"\n\s*```\s*$", "", fragment)
        try:
            parsed = yaml.safe_load(fragment)
        except yaml.YAMLError:
            return 0.0, "niepoprawna składnia YAML"
        if not isinstance(parsed, dict) or not isinstance(parsed.get("LISTA"), list) or len(parsed["LISTA"]) != 3:
            return 0.0, "lista musi mieć trzy pozycje"
        typ = _norm(body[:marker.start()])
        liczba = any(x in typ for x in ("liczb", "int", "integer", "number"))
        napis = any(x in typ for x in ("napis", "string", "str"))
        if not (liczba and napis):
            return 0.5, "wymagane oba typy: liczba i napis"
        return 1.0, "ok"

    _ev.requires = getattr(baza, "requires", None)
    return _ev

_T: list[Task] = [
    Task(key="yaml-podstawy", domain="yaml", kind="text", level=1,
             tags=["statyczna"],
             title="YAML: typy i wcięcia (banalne)",
             # B.2t: PROMPT PRZEFORMULOWANY — wymaga KONKRETNEGO FORMATU.
             # Grupa `["-"]` dawala 0,50 za SAMA liste punktowana (myslnik stoi
             # w kazdym wypunktowaniu). Myslnika usunac nie mozna — to skladnia
             # YAML — wiec zadanie mowi wprost, co ma byc w ktorej linii.
             prompt=("Czym różni się `key: 123` od `key: \"123\"` w YAML?\n"
                     "Podaj odpowiedź w formacie (lista blokowa lub przepływowa):\n"
                     "TYP: <jaki typ ma `123`, a jaki `\"123\">\n"
                     "LISTA: <poprawna trzyelementowa lista YAML>"),
             max_tokens=250,
             evaluator=_yaml_lista_eval(must_have([
                 # `str` zostaje, bo jest nazwą typu w YAML/Pythonie, nie slowem.
                 [["liczba", "liczbą", "int", "integer", "number"],
                  ["napis", "napisu", "string", "str"]],
                 # Trzy pozycje pilnuje bramka `_yaml_lista_eval`; tu wystarczy,
                 # ze odpowiedz w ogole mowi o liscie (blokowo lub przeplywowo).
                 ["lista", "list", "- ", "["],
             ])),
             expect="TYP: Bez cudzysłowów liczba (int), w cudzysłowach napis (str).\n"
                    "LISTA: [a, b, c]",
             solution=("TYP: bez cudzysłowów 123 to liczba całkowita (int), "
                       "a w cudzysłowach to napis (string).\n"
                       "LISTA:\n- jabłko\n- gruszka\n- śliwka"),
        )
]


def fill() -> None:
    register(_T)
