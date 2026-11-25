"""Git: zadania oceniane przez PRAWDZIWE wykonanie poleceń w tymczasowym repozytorium.

Każde zadanie ma `solution` = sekwencję poleceń, która w testach harnessu musi dać
pełny wynik, oraz `evaluator` uruchamiający polecenia kandydata na identycznie
przygotowanym repozytorium (stałe daty → deterministyczne hashe).
"""
from __future__ import annotations

from . import Task, register
from ._ext import git_required_actions
from ._ext import git_eval, kw

_T: list[Task] = []

SETUP_BASIC = [
    "git init -q -b main",
    "printf 'a\n' > a.txt && git add . && git commit -qm 'init'",
    "printf 'b\n' > b.txt && git add . && git commit -qm 'drugi'",
    "printf 'c\n' > c.txt && git add . && git commit -qm 'trzeci'",
]


def fill() -> None:
    register(_T)


_T += [
    Task(key="git-commit-amend", domain="git", difficulty=2, lang="pl", title="Git: poprawka ostatniego commita",
         prompt=("Ostatni commit ma zły komunikat `init2` i brakuje w nim pliku `b.txt` (istnieje w katalogu, "
                 "nie jest w indeksie). Napisz polecenia, które dodadzą plik do ostatniego commita i zmienią "
                 "jego treść na `feat: dodaj b`, bez tworzenia nowego commita.\nZwróć polecenia w ```bash."),
         max_tokens=400,
         evaluator=git_eval(SETUP_BASIC[:2] + ["rm -f b.txt && printf 'x\n' > x.txt && git add x.txt && git commit -qm 'init2'",
                                               "printf 'b\n' > b.txt"],
                            ["git add b.txt && git commit --amend -m 'feat: dodaj b'"],
                            ["commit:feat: dodaj b", "file:b.txt", "cmd:git log --oneline | wc -l::2", 'mustcmd:git cat-file -e HEAD:b.txt && test "$(git show HEAD:b.txt)" = b && test "$(git show HEAD:x.txt)" = x && printf VERIFIED::VERIFIED', 'rc:0']),
         solution="git add b.txt\ngit commit --amend -m \"feat: dodaj b\"",
         expect="git add b.txt && git commit --amend -m 'feat: dodaj b' — poprawia ostatni commit (2 commity razem, nie 3)."),
    Task(key="git-cherry-pick", domain="git", difficulty=3, lang="pl", title="Git: przeniesienie commita",
         prompt=("Na branchu `feature` jest commit `fix: literówka` (hash widoczny w `git log`). Chcesz przenieść "
                 "tylko ten commit na `main`. Napisz polecenia (uwzględnij przełączenie branchy).\n"
                 "Zwróć polecenia w ```bash."),
         max_tokens=450,
         evaluator=git_eval(["git init -q -b main", "printf 'a\n' > a.txt && git add . && git commit -qm 'init'",
                             "git checkout -q -b feature", "printf 'f\n' > f.txt && git add . && git commit -qm 'feat: nowe'",
                             "printf 'fix\n' > fix.txt && git add . && git commit -qm 'fix: literówka'",
                             "git checkout -q main"],
                            ["git cherry-pick feature"],
                            ["branch:main", "file:fix.txt", "commit:fix: literówka", 'mustcmd:test "$(git rev-list --count HEAD)" = 2 && test "$(git log -1 --format=%s)" = "fix: literówka" && test "$(git show HEAD:fix.txt)" = fix && test "$(git diff --name-only HEAD^ HEAD)" = fix.txt && ! git cat-file -e HEAD:f.txt 2>/dev/null && printf VERIFIED::VERIFIED', 'rc:0']),
         solution="git checkout main\ngit cherry-pick feature",
         expect="git checkout main && git cherry-pick feature (lub git cherry-pick <hash> po sprawdzeniu git log feature)"),
    Task(key="git-rebase-interactive", domain="git", difficulty=3, lang="pl", title="Git: squash dwóch commitów",
         prompt=("Masz 3 commity: `init`, `feat: a`, `feat: b`. Chcesz połączyć dwa ostatnie w jeden o treści "
                 "`feat: a+b`. Podaj polecenie rebase (bez interaktywnego edytora — użyj `GIT_SEQUENCE_EDITOR`) "
                 "lub inne podejście z `reset`.\nZwróć polecenia w ```bash."),
         max_tokens=600,
         evaluator=git_eval(SETUP_BASIC,
                            ["git reset --soft HEAD~2 && git commit -m 'feat: a+b'"],
                            ["commit:feat: a+b", "cmd:git log --oneline | wc -l::2", 'mustcmd:test "$(git show HEAD:b.txt)" = b && test "$(git show HEAD:c.txt)" = c && printf VERIFIED::VERIFIED', 'rc:0']),
         solution="git reset --soft HEAD~2\ngit commit -m \"feat: a+b\"",
         expect="git reset --soft HEAD~2 && git commit -m 'feat: a+b' (albo rebase -i z fixup i GIT_SEQUENCE_EDITOR)."),
    Task(key="git-bisect", domain="git", difficulty=3, lang="pl", title="Git: znajdowanie commita z błędem",
         prompt=("Wiesz, że commit `init` działa, a `trzeci` nie. Opisz algorytm `git bisect` w 4 krokach: "
                 "start, oznaczenie dobrego, złego, sprawdzenie i zakończenie. Podaj konkretne komendy.\n"
                 "Polecenia w ```bash."),
         max_tokens=500,
         evaluator=kw([("start", ["git bisect start"]), ("good", ["git bisect good"]),
                       ("bad", ["git bisect bad"]), ("reset", ["git bisect reset"])]),
         expect="git bisect start; git bisect good <hash>; git bisect bad <hash>; test; powtarzaj good/bad; "
                "git bisect reset"),
    Task(key="git-blame-log", domain="git", difficulty=2, lang="pl", title="Git: kto zmienił linię",
         prompt=("W pliku `a.txt` linia 1 została zmieniona. Podaj polecenia, które wskażą autora tej zmiany "
                 "oraz commit, w którym linia powstała, wraz z krótkim hashem i datą. Dwa polecenia w ```bash."),
         max_tokens=550,
         evaluator=kw([("blame", ["git blame"]), ("-l lub -L 1", ["-l", "-l 1", "-l1", "-sl", "-lsl"]),
                       ("log -p/-S", ["git log", "-p", "--oneline", "-s", "-l"]),
                       ("hash+data", ["--date", "-h", "--pretty", "short", "abbrev", "date", "data", "format", "iso",
                                        "git blame", "git log", "%h", "%ad", "-L"])]),
         expect="git blame -L 1,1 a.txt oraz git log -p -L 1,1:a.txt (albo git log -S 'zmieniona treść' --oneline)"),
    Task(key="git-remote-fetch", domain="git", difficulty=2, lang="pl", title="Git: praca z remote",
         prompt=("Czym różni się `git fetch` od `git pull`? Jak sprawdzić, co jest w origin/main, czego nie ma "
                 "lokalnie? Podaj dwa polecenia w ```bash i jedno zdanie wyjaśnienia."),
         max_tokens=800,
         evaluator=kw([("fetch", ["git fetch"]), ("pull", ["pull", "fetch + merge", "fetch i merge", "rebase"]),
                       ("porównanie", ["git log", "origin/main", "..head", "diff"])]),
         expect="`git fetch` pobiera obiekty i aktualizuje origin/main, nie zmieniając HEAD; `git pull` = fetch + merge "
                "(lub rebase). Podgląd: `git fetch && git log --oneline HEAD..origin/main` (albo `git diff HEAD origin/main`)."),
    Task(key="git-tag", domain="git", difficulty=1, lang="pl", title="Git: tagowanie wydania",
         prompt=("Utwórz tag adnotowany `v1.0.0` z opisem `Release 1.0.0` i wypchnij go do origin. Podaj oba "
                 "polecenia w ```bash i wyjaśnij różnicę między tagiem lekkim a adnotowanym (1 zdanie)."),
         max_tokens=400,
         evaluator=git_required_actions(kw([("tag -a", ["tag -a", "tag  -a", "-a v1.0.0", "git tag -a"]), ("message", ["-m"]),
                       ("push tag", ["push origin", "push --tags"])]), "tag"),
         expect="git tag -a v1.0.0 -m 'Release 1.0.0'; git push origin v1.0.0. Tag adnotowany ma autora, datę i "
                "wiadomość (obiekt), lekki to tylko wskaźnik na commit."),
    Task(key="git-stash", domain="git", difficulty=2, lang="pl", title="Git: stash",
         prompt=("Masz niezacommitowane zmiany, ale musisz szybko przełączyć branch. Napisz polecenia: schowanie "
                 "zmian, przełączenie na `hotfix`, powrót i przywrócenie zmian (łącznie z nieśledzonymi plikami).\n"
                 "Zwróć polecenia w ```bash."),
         max_tokens=800,
         evaluator=git_required_actions(kw([("stash -u", ["stash", "-u", "--include-untracked", "untracked"]),
                       ("checkout", ["checkout", "switch"]), ("pop/apply", ["pop", "apply"])]), "stash"),
         expect="git stash push -u -m 'wip'; git switch hotfix; ...; git switch -; git stash pop"),
    Task(key="git-merge-conflict", domain="git", difficulty=3, lang="pl", title="Git: rozwiązywanie konfliktu",
         prompt=("Opisz w 4 krokach procedurę rozwiązania konfliktu merge w pliku `a.txt`: jak znaleźć pliki "
                 "w konflikcie, jak oznaczyć rozwiązanie, jak dokończyć merge i jak przerwać, by wrócić do "
                 "stanu sprzed. Polecenia w ```bash."),
         max_tokens=1150,
         evaluator=git_required_actions(kw([("status/diff", ["git status", "git diff", "--name-only", "unmerged"]),
                       ("edycja markerów", ["<<<<<<<", ">>>>>>>", "edyt", "marker", "rozwiąż", "rozwiaz"]),
                       ("add+commit", ["git add", "git commit", "git merge --continue"]),
                       ("abort", ["merge --abort", "abort"])]), "merge"),
         expect="git status/diff --name-only → edycja markerów <<<<<<< ======= >>>>>>> → git add a.txt && "
                "git commit (lub git merge --continue) → w razie problemu git merge --abort."),
    Task(key="git-revert-reset", domain="git", difficulty=3, lang="pl", title="Git: cofanie zmian",
         prompt=("Czym różni się `git revert <hash>` od `git reset --hard <hash>`? Który jest bezpieczny na "
                 "wspólnym branchu i dlaczego? Maksymalnie 3 zdania."),
         max_tokens=400,
         evaluator=kw([("revert nowy commit", ["nowy commit", "odwrotn", "odwraca", "cofa efekt", "nowego commita"]),
                       ("reset przepisuje", ["przepisuj", "usuwa historię", "usuwa historie", "przesuwa", "przestawia"]),
                       ("bezpieczeństwo", ["wspóln", "wspoln", "remote", "push -f", "force", "bezpieczn"])]),
         expect="`revert` tworzy nowy commit odwracający zmiany (historia zostaje, bezpieczny na współdzielonym "
                "branchu). `reset --hard` przesuwa wskaźnik i kasuje zmiany z historii/roboczej — wymaga push -f "
                "i psuje pracę innych."),
    Task(key="git-reflog-ratunek", domain="git", difficulty=3, lang="pl", tags=["edge"],
         title="Edge case: odzyskanie po reset --hard",
         prompt=("Zrobiłeś `git reset --hard HEAD~3` i zniknęły 3 commity. Jak je odzyskać? Podaj polecenia "
                 "(reflog + branch/reset) w ```bash i wyjaśnij, dlaczego dane nadal istnieją."),
         max_tokens=600,
         evaluator=kw([("reflog", ["reflog"]), ("reset/branch", ["reset --hard", "branch", "checkout"]),
                       ("dlaczego", ["obiekt", "niedostęp", "niedostep", "garbage", "gc", "wskaźnik", "wskaznik"])]),
         expect="git reflog → znajdź hash sprzed resetu → git reset --hard <hash> (albo git branch odzyskany <hash>). "
                "Commity nadal istnieją jako obiekty w bazie; reset tylko przesunął wskaźnik, a gc usuwa je później."),
    Task(key="git-worktree", domain="git", difficulty=3, lang="pl", title="Git: worktree i submoduły",
         prompt=("Jak pracować równolegle na dwóch branchach bez klonowania repozytorium? Podaj polecenie `git worktree` "
                 "oraz jedno ograniczenie (czego nie można zrobić na tym samym branchu)."),
         max_tokens=550,
         evaluator=kw([("worktree add", ["git worktree add"]), ("branch", ["branch", "-b", "gałą", "gałę", "gala", "gale"]),
                       ("ograniczenie", ["ten sam branch", "tego samego branchu", "tej samej gałęzi", "tej samej galezi",
                                        "jednocześ", "jednoczes", "zajęt", "zajet", "jeden branch"])]),
         expect="git worktree add ../hotfix hotfix — osobny katalog roboczy dla brancha. Ograniczenie: nie można "
                "mieć tego samego brancha check-outowanego w dwóch worktree jednocześnie."),
    Task(key="git-real-merge-branch", domain="git", difficulty=2, lang="pl", title="Git: praca na branchu (realny test)",
         prompt=("Napisz polecenia: utwórz branch `feature`, przełącz się na niego, dodaj plik `f.txt` z treścią "
                 "`x`, zacommituj jako `feat: f`, wróć na `main` i zmerguj `feature` (fast-forward też OK).\n"
                 "Zwróć polecenia w ```bash."),
         max_tokens=450,
         evaluator=git_eval(["git init -q -b main", "printf 'a\n' > a.txt && git add . && git commit -qm 'init'"],
                            ["git switch -c feature", "printf 'x\n' > f.txt", "git add f.txt",
                             "git commit -m 'feat: f'", "git switch main", "git merge feature"],
                            ["branch:main", "file:f.txt", "commit:feat: f", "cmd:git log --oneline | wc -l::2", 'mustcmd:git show-ref --verify --quiet refs/heads/feature && git merge-base --is-ancestor feature main && test "$(git show feature:f.txt)" = x && test "$(git show HEAD:f.txt)" = x && test "$(git log -1 --format=%s feature)" = "feat: f" && printf VERIFIED::VERIFIED', 'rc:0']),
             solution="git switch -c feature\necho x > f.txt\ngit add f.txt\n"
                      "git commit -m \"feat: f\"\ngit switch main\ngit merge feature",
         expect="git switch -c feature; ...; git commit -m 'feat: f'; git switch main; git merge feature"),
    Task(key="git-real-tag", domain="git", difficulty=2, lang="pl", title="Git: tag wydania (realny test)",
         prompt=("W repozytorium z jednym commitem utwórz tag adnotowany `v2.0.0` z opisem `Wydanie 2.0`.\n"
                 "Zwróć polecenie w ```bash."),
         max_tokens=400,
         evaluator=git_eval(["git init -q -b main", "printf 'a\n' > a.txt && git add . && git commit -qm 'init'"],
                            ["git tag -a v2.0.0 -m 'Wydanie 2.0'"],
                            ["cmd:git tag -l::v2.0.0", "cmd:git cat-file -t v2.0.0::tag", 'mustcmd:test "$(git for-each-ref --format=\'%(contents:subject)\' refs/tags/v2.0.0)" = "Wydanie 2.0" && printf VERIFIED::VERIFIED', 'rc:0']),
         solution="git tag -a v2.0.0 -m \"Wydanie 2.0\"",
         expect="git tag -a v2.0.0 -m 'Wydanie 2.0'"),
    Task(key="git-real-ignore", domain="git", difficulty=2, lang="pl", title="Git: .gitignore (realny test)",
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
         expect="*.log / build/* / !build/keep.txt — wyjątek musi być po regule ogólnej."),
    Task(key="git-real-przygotowanie-pr", domain="git", difficulty=3, lang="pl",
         title="Git: przygotowanie brancha do PR (realny test)",
         prompt=("Masz 3 commity na `main`. Chcesz utworzyć branch `feat/raport`, dodać do niego dwa commity "
                 "(`feat: raport`, `test: raport`) ze zmianami w `r.txt` i `t.txt`, i pozostawić `main` bez zmian.\n"
                 "Zwróć polecenia w ```bash."),
         max_tokens=500,
         evaluator=git_eval(SETUP_BASIC + ["git rev-parse main > .git/lb-main-original"],
                            ["git switch -c feat/raport", "printf 'r\n' > r.txt", "git add r.txt",
                             "git commit -m 'feat: raport'", "printf 't\n' > t.txt", "git add t.txt",
                             "git commit -m 'test: raport'"],
                            ["branch:feat/raport", "file:r.txt", "file:t.txt", "commit:test: raport",
                             "cmd:git log --oneline main | wc -l::3", 'mustcmd:test "$(git rev-parse main)" = "$(cat .git/lb-main-original)" && test "$(git rev-list --count main..HEAD)" = 2 && test "$(git log -1 --format=%s HEAD^)" = "feat: raport" && test "$(git log -1 --format=%s HEAD)" = "test: raport" && git cat-file -e HEAD^:r.txt && git cat-file -e HEAD:t.txt && git diff --name-only HEAD^^ HEAD^ | grep -Fxq r.txt && git diff --name-only HEAD^ HEAD | grep -Fxq t.txt && printf VERIFIED::VERIFIED', 'rc:0']),
             solution="git switch -c feat/raport\necho r > r.txt\ngit add r.txt\ngit commit -m 'feat: raport'\n"
                      "echo t > t.txt\ngit add t.txt\ngit commit -m 'test: raport'",
         expect="git switch -c feat/raport + dwa commity; `git log --oneline main` nadal ma 3 commity."),
    Task(key="git-pulapka-force-push", domain="git", difficulty=3, lang="pl", tags=["edge"],
         title="Pułapka: force push na main",
         prompt=("Kolega zrobił `git push --force` na `main` i zniknęły commity innych. Jak je odzyskać i jak "
                 "zapobiec temu w przyszłości? Podaj po jednym konkretnym rozwiązaniu na oba punkty."),
         max_tokens=800,
         evaluator=kw([("reflog/origin", ["reflog", "origin/main", "odzysk", "hash"]),
                       ("ochrona brancha", ["protected", "ochrona", "allow force", "force push off", "ruleset", "branch protection"])]),
         expect="Odzyskanie: na klonie, który ma stare commity — `git reflog`/`git log origin/main` i push z "
                "poprawnym hashem (`git push --force-with-lease origin <hash>:main`). Profilaktyka: włącz branch "
                "protection / ruleset blokujący force push do main."),
    Task(key="git-submodule-vs-subtree", domain="git", difficulty=3, lang="pl", title="Git: submoduł czy subtree",
         prompt=("Porównaj `git submodule` i `git subtree`: po dwie zalety/wady oraz wskaż, który wybrać, gdy "
                 "zespół nie zna Gita (uzasadnij jednym zdaniem)."),
         max_tokens=800,
         evaluator=kw([("submodule wady", ["trzeba inicjali", "git submodule update", "wskaźnik", "wskaznik", "łatwo zapomnie", "latwo zapomnie", "osobn"]),
                       ("subtree zalety", ["skopiowan", "bez dodatkowej wiedzy", "zwykł", "zwykl", "jeden klon"]),
                       ("wybór", ["subtree", "submoduł", "submodul"])]),
         expect="Submoduł: tylko wskaźnik do commita, wymaga `git submodule update --init`, łatwo zapomnieć o "
                "aktualizacji; ale czysta historia i niezależne repo. Subtree: kod skopiowany do repo, zwykły "
                "clone wystarcza, ale historia się rozrasta i mergowanie jest trudniejsze. Dla zespołu bez "
                "doświadczenia — subtree."),
]
