# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=git-real-ignore
# verifier_kind=consistency
# execution_requirement=always
# capability_group=infra_chmura_devops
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
"""git-real-ignore — Git: .gitignore (realny test)

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import git_eval

_T: list[Task] = [
    Task(key="git-real-ignore", domain="git", level=2, lang="pl", title="Git: .gitignore (realny test)",
         prompt=("W katalogu roboczym są `app.log` (ma być ignorowany) i `build/keep.txt` (ma być w repo), "
                 "a `build/x.bin` ma być ignorowany. Napisz polecenia, które utworzą `.gitignore` z regułami "
                 "`*.log`, `build/*`, `!build/keep.txt` i dodadzą pliki do indeksu (także `build/keep.txt`).\n"
                 "Zwróć polecenia w ```bash."),
         max_tokens=450,
         evaluator=git_eval(["git init -q -b main", "printf 'a\n' > a.txt && git add . && git commit -qm 'init'",
                             "mkdir -p build && printf 'z\n' > build/x.bin && printf 'k\n' > build/keep.txt",
                             "printf 'l\n' > app.log"],
                            ["git add ."],
                            ["grep:.gitignore::*.log", "grep:.gitignore::!build/keep.txt",
                             "cmd:git check-ignore app.log::app.log", "cmd:git ls-files build/::build/keep.txt", 'mustcmd:grep -Fxq "build/*" .gitignore && git check-ignore -q --no-index build/x.bin && git ls-files --error-unmatch build/keep.txt .gitignore >/dev/null && ! git ls-files --error-unmatch build/x.bin >/dev/null 2>&1 && printf VERIFIED::VERIFIED', 'rc:0']),
         solution=("cat > .gitignore <<'EOF'\n*.log\nbuild/*\n!build/keep.txt\nEOF\n"
                   "git add .gitignore\ngit add -f build/keep.txt"),
         expect="```bash\ncat > .gitignore <<'EOF'\n*.log\nbuild/*\n!build/keep.txt\nEOF\ngit add .gitignore\ngit add -f build/keep.txt\n```")
]


def fill() -> None:
    register(_T)
