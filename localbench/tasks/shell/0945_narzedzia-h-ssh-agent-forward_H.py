"""narzedzia-h-ssh-agent-forward — Narzędzia: przekazywanie agenta SSH (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='narzedzia-h-ssh-agent-forward', domain='narzedzia', difficulty=3, tags=["edge"],
             title='Narzędzia: przekazywanie agenta SSH (H)',
             prompt='Przez ssh -A na serwerze pośrednim widać twoje klucze agenta. Co to znaczy dla bezpieczeństwa i jak to ograniczyć?',
             max_tokens=900,
             evaluator=must_have([
                 ['ssh_auth_sock', 'gniazdo', 'przekazywanie agenta', 'podpisanie'],
                 ['zaufan', 'obcym', 'root', 'administrator'],
                 ['socket', 'ssh_auth_sock', 'połączen'],
                 ['bez -a', 'bez przekazywania', 'proxyjump', 'forwardagent no',
                  'no-agent-forwarding', 'wylacz przekazywanie', 'wyłącz przekazywanie'],
             ]),
             solution='Przekazywanie AGENTA (-A) tworzy na serwerze gniazdo SSH_AUTH_SOCK, przez które serwer może prosić TWÓJ lokalny agent o podpisanie czegokolwiek, do czego klucz ma prawo. Konsekwencja: administrator (root) serwera pośredniego może użyć tego gniazda i zalogować się wszędzie tam, gdzie klucz daje dostęp — mimo że samego klucza nie skopiował. To klasyczny błąd przy przeskokach przez maszynę, której nie w pełni ZAUFASZ. Ograniczenia: nie używaj -A do maszyn, którym nie ufasz; konfiguruj przekazywanie tylko dla konkretnych hostów w ~/.ssh/config (ForwardAgent yes przy jednym wpisie); ogranicz klucz w authorized_keys opcjami (from=, command=, no-agent-forwarding). Alternatywa: ProxyJump (ssh -J), które łączy się bezpośrednio z celem, bez zostawiania agenta na pośredniku.',
             expect='Serwer z -A może użyć twojego agenta do podpisania dowolnego żądania — root pośrednika przejmuje twoją tożsamość. Używaj ProxyJump, ogranicz klucze, nie włączaj ForwardAgent globalnie.')
]


def fill() -> None:
    register(_T)
