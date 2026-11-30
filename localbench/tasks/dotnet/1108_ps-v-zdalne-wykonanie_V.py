# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ps-v-zdalne-wykonanie
# verifier_kind=rubric_judge
# execution_requirement=none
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""ps-v-zdalne-wykonanie — PowerShell: polecenia zdalne działają u jednego administratora

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ps-v-zdalne-wykonanie", domain="powershell", level=5,
             tags=["statyczna"],
             title="PowerShell: polecenia zdalne działają u jednego administratora",
             prompt=(
                 "Skrypt uruchamiany zdalnie działa na jednej maszynie, a na innej zgłasza brak "
                 "uprawnień, choć konto jest to samo. Wyjaśnij, od czego zależy uwierzytelnienie "
                 "przy połączeniu zdalnym."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["kerberos", "ntlm", "negotiate"],
                 ["autoryzacj", "acl", "security descriptor", "uprawnienia endpoint"],
                 ["winrm", "konfiguracj", "endpoint"],
                 ["poświadczen", "poswiadczen", "credential", "tożsamoś", "tozsamos"],
             ]),
             solution=("Uwierzytelnienie i autoryzacja to osobne etapy. Sprawdź mechanizm "
                       "Kerberos lub NTLM, nazwę hosta i SPN, konto i poświadczenia oraz WinRM. "
                       "To samo konto może mieć inne uprawnienia lub ACL konfiguracji endpointu "
                       "na obu maszynach; porównaj także ograniczenia UAC. Jeśli polecenie z hosta "
                       "zdalnego używa trzeciego zasobu, sprawdź dodatkowo drugi hop i delegację; "
                       "sama odmowa nie dowodzi tej przyczyny."),
             expect="Porównaj Kerberos/NTLM, poświadczenia, WinRM i uprawnienia endpointu; drugi hop i delegację sprawdzaj, jeśli występuje trzeci zasób.")
]


def fill() -> None:
    register(_T)
