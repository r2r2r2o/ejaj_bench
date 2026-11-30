# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pg-rls-statycznie
# verifier_kind=consistency
# execution_requirement=none
# capability_group=bazy_orm
# answer_schema={"max_chars":1800,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""pg-rls-statycznie — PostgreSQL: RLS — polityka dopasowana do użytkownika

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _rls_owner_policy(text: str, reference: str = '') -> tuple[float, str]:
    """Konserwatywna kontrola typowej składni; NIE wykonuje SQL ani nie dowodzi RLS."""
    import re
    original = text or ''
    # SQL comments cannot provide executable statements, but they may contain
    # the requested natural-language explanation. Keep both views separate.
    body = re.sub(r'/\*.*?\*/|--[^\n]*', '', original, flags=re.S)
    # PostgreSQL folds *unquoted* identifiers to lower case; quoted names are
    # case-sensitive and must refer to the actual lower-case table/column.
    # Scope remains a narrow static recognizer, not SQL name resolution.
    schema = r'(?:public|"(?-i:public)")'
    table = r'(?:' + schema + r'\s*\.\s*)?(?:dokumenty|"(?-i:dokumenty)")'
    column = r'(?:wlasciciel|"(?-i:wlasciciel)")'
    policy_name = r'(?:"[\w]+"|[\w]+)'
    alter = list(re.finditer(r'(?i)\bALTER\s+TABLE\s+(?:ONLY\s+)?' + table + r'\s+ENABLE\s+ROW\s+LEVEL\s+SECURITY\s*;', body))
    policies = list(re.finditer(r'(?i)\bCREATE\s+POLICY\s+' + policy_name + r'\s+ON\s+' + table + r'(?=\s)[^;]*;', body))
    if len(alter) != 1 or len(policies) != 1:
        return 0.0, 'wymagane jedno ALTER TABLE i jedna polityka na dokumenty'
    # Po poprawnym ENABLE/CREATE nie może następować instrukcja wyłączająca
    # RLS lub zmieniająca/usuwająca politykę. To wciąż kontrola składni kilku
    # jawnych form, nie wykonanie SQL ani ogólny parser (dynamiczne SQL i inne
    # sposoby zmiany uprawnień nie są tu rozstrzygane).
    unsafe = (
        r'\bALTER\s+TABLE\s+(?:ONLY\s+)?' + table + r'\s+DISABLE\s+ROW\s+LEVEL\s+SECURITY\b',
        r'\b(?:ALTER|DROP)\s+POLICY\s+(?:IF\s+EXISTS\s+)?' + policy_name + r'\s+ON\s+' + table + r'(?![\w])',
    )
    if any(re.search(p,body,flags=re.I) for p in unsafe):
        return 0.0, 'dodatkowa instrukcja może wyłączyć RLS lub zmienić/usunąć politykę'
    if alter[0].start() > policies[0].start():
        return 0.0, 'najpierw ENABLE, potem CREATE POLICY'
    policy = policies[0].group()
    pat = (r'(?is)^\s*CREATE\s+POLICY\s+' + policy_name + r'\s+ON\s+' + table
           + r'\s+(?:AS\s+PERMISSIVE\s+)?(?:FOR\s+(?:SELECT|ALL)\s+)?(?:TO\s+PUBLIC\s+)?USING\s*\(\s*'
           + r'(?:' + column + r'\s*=\s*current_user|current_user\s*=\s*' + column + r')'
           + r'\s*\)\s*;\s*$')
    predicate = bool(re.fullmatch(pat, policy))
    from localbench.util import fold_diacritics
    normal=fold_diacritics(original.lower())
    default_deny = bool(re.search(r'default\s+deny|domysln\w*[^.\n]{0,60}(?:brak|odmow|zablok)|bez\s+polityk\w*[^.\n]{0,60}(?:nikt|brak|odmow|nie\s+(?:wid|zobacz))', normal))
    # Nie uznajemy samej nazwy mechanizmu, kiedy odpowiedź jawnie i bez
    # sprostowania zaprzecza jego obowiązywaniu. To lista kilku konstrukcji,
    # nie ogólne rozumienie negacji ani rozróżnianie wszystkich cytatów.
    denial=re.compile(r'\b(?:(?:nie\s+(?:ma|obowiazuje|zachodzi)|brak)\s+(?:tu\s+)?default\s+deny|default\s+deny\s+(?:nie\s+(?:obowiazuje|zachodzi|dziala)|jest\s+(?:bledn\w*|falszyw\w*)))\b')
    false_deny=False
    for m in denial.finditer(normal):
        prefix=normal[max(0,m.start()-35):m.start()]
        if re.search(r'(?:nieprawda|falsz|nie\s+jest\s+prawda)\s*[,,:]?\s*(?:ze\s+)?$',prefix):
            continue
        false_deny=True
    ok = predicate and default_deny and not false_deny
    return (1.0 if ok else 0.0), f'predykat wlasciciel=current_user={predicate} | default deny={default_deny} | jawne zaprzeczenie={false_deny}'

_T: list[Task] = [
    Task(key="pg-rls-statycznie", domain="postgres", kind="text", level=4,
             tags=["statyczna", "edge"],
             title="PostgreSQL: RLS — polityka dopasowana do użytkownika",
             prompt=("Tabela `dokumenty(id, wlasciciel text, tresc text)` ma być odfiltrowana na "
                     "poziomie bazy tak, aby każdy widział wyłącznie własne wiersze. Napisz dwa "
                     "polecenia SQL: pierwsze włącza mechanizm bezpieczeństwa wierszy, drugie "
                     "definiuje regułę dopuszczającą wiersze, gdzie kolumna `wlasciciel` równa się "
                     "aktualnemu użytkownikowi sesji. Wyjaśnij, jaki jest stan domyślny po samym "
                     "włączeniu mechanizmu."),
             max_tokens=450,
             evaluator=_rls_owner_policy,
             expect="ALTER TABLE dokumenty ENABLE ROW LEVEL SECURITY; CREATE POLICY wlasciciel_polityka "
                    "ON dokumenty FOR SELECT USING (wlasciciel = current_user); Sam ENABLE nic nie "
                    "przefiltruje — bez polityki obowiązuje default deny dla ról podlegających RLS, "
                    "a superuser/owner i tak RLS omija.",
             solution="ALTER TABLE dokumenty ENABLE ROW LEVEL SECURITY;\n"
                      "CREATE POLICY wlasciciel_select ON dokumenty FOR SELECT USING (wlasciciel = current_user);\n"
                      "Samo ENABLE włącza default deny dla użytkowników podlegających RLS. "
                      "Właściciel tabeli zwykle omija RLS, podobnie jak superuser i role BYPASSRLS; "
                      "polityka USING decyduje, które wiersze są widoczne pozostałym.")
]


def fill() -> None:
    register(_T)
