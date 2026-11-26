"""ps-v-zdalne-wykonanie — PowerShell: polecenia zdalne działają u jednego administratora

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ps-v-zdalne-wykonanie", domain="powershell", difficulty=4,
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
