# Raport szczegółowy: odpowiedzi modeli na każde zadanie

**Przebieg:** 2026-11-10 10:22:08 → 2026-11-10 12:21:28  
**Modele:** `qwen2.5-1.5b-instruct-q4`  
**Liczba testów na model:** 113  

Legenda: ✅ poprawna · 🟡 częściowa (punktacja częściowa) · ❌ błędna. Dla każdego testu podano odpowiedź modelu i odpowiedź wzorcową.

## git

### `git-commit-amend` — Git: poprawka ostatniego commita (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ✅ poprawna | ```bash<br>git add -f b.txt<br>git commit --amend --no-edit --message="feat: dodaj b"<br>``` |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
git add b.txt
git commit --amend -m "feat: dodaj b"
```

</details>

_Kryteria oceny: 100% | commit:feat: dodaj b=ok | file:b.txt=ok | cmd:git log --oneline | wc -l::2=ok
[main 877ea75] feat: dodaj b
 Date: Thu Jan 1 10:00:00 2026 +0000
 2 files changed, 2 insertions(+)
 create mode 100644 b.txt
 create mode 100644 x.txt
_

### `git-cherry-pick` — Git: przeniesienie commita (trudność: 3)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | 🟡 częściowa (0.33) | ```bash<br>git checkout main<br>git merge feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feat<br>… (obcięto) |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
git checkout main
git cherry-pick feature
```

</details>

_Kryteria oceny: 33% | branch:main=ok | file:fix.txt=NIE | commit:fix: literówka=NIE
Already on 'main'
merge: feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature/feature_

### `git-rebase-interactive` — Git: squash dwóch commitów (trudność: 3)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ❌ błędna | ```bash<br>git rebase -i feat: a+b<br>``` |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
git reset --soft HEAD~2
git commit -m "feat: a+b"
```

</details>

_Kryteria oceny: 0% | commit:feat: a+b=NIE | cmd:git log --oneline | wc -l::2=NIE
fatal: invalid upstream 'feat:'
_

### `git-bisect` — Git: znajdowanie commita z błędem (trudność: 3)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | 🟡 częściowa (0.75) | Oto algorytm `git bisect` w 4 krokach:<br><br>1. **Start**: Wprowadź `git bisect start` aby zacząć analizę.<br><br>2. **Oznacz dobrego**: Wprowadź `git bisect good` aby oznaczyć, że pierwszy commit jest dobrym.<br><br>3. **Oznacz złego**: Wprowadź `git bisect bad` aby oznaczyć, że ostatni commit jest błędny.<br><br>4. **Sprawdzenie**: Wprowadź `git bisect run <commit>` aby uruchomić kod dla określonego commit. Jeśli commit jest dobrym, zostanie on oznaczony jako dobry. Jeśli commit jest błędny, zostanie on oznaczony jako złej.<br><br>Komendy w `bash`:<br><br>```bash<br>git bisect start<br>git bisect good<br>git bisect bad<br>git bisect run <commit><br>```<br><br>Pamiętaj, że `git bisect run` wymaga commitu jako argumenta. |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
git bisect start; git bisect good <hash>; git bisect bad <hash>; test; powtarzaj good/bad; git bisect reset
```

</details>

_Kryteria oceny: start=ok | good=ok | bad=ok | reset=NIE_

### `git-blame-log` — Git: kto zmienił linię (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | 🟡 częściowa (0.50) | Poniżej znajduje się polecenie, które wskaże autora zmiany i commit, w którym linia została utworiona, wraz z hashem i datą.<br><br>```bash<br>git log --oneline --author="Autor zmiany" --grep="zmiana linii"<br>```<br><br>Poniżej znajduje się polecenie, które wskaże autora zmiany i commit, w którym linia została utworiona, wraz z hashem i datą.<br><br>```bash<br>git log --oneline --author="Autor zmiany" --grep="zmiana linii" --pretty=format:"%h %ad %s"<br>``` |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
git blame -L 1,1 a.txt oraz git log -p -L 1,1:a.txt (albo git log -S 'zmieniona treść' --oneline)
```

</details>

_Kryteria oceny: blame=NIE | -l lub -L 1=NIE | log -p/-S=ok | hash+data=ok_

### `git-remote-fetch` — Git: praca z remote (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ✅ poprawna | `git fetch` i `git pull` są both ways, ale mają różne cechy i warunki użycia.<br><br>`git fetch`:<br>- Umożliwia pobranie zmian z remontry (origin).<br>- Nie zmienia stanu lokalnego repo.<br>- Umożliwia sprawdzanie, co jest w remontrze, ale nie w lokalnym repo.<br><br>`git pull`:<br>- Umożliwia both ways, ale jest bardziej skomplikowany.<br>- Zmienia stan lokalnego repo.<br>- Umożliwia sprawdzanie, co jest w remontrze i w lokalnym repo.<br><br>Aby sprawdzić, co jest w origin/main, czego nie ma lokalnie:<br><br>```bash<br>git fetch origin<br>git diff origin/main<br>```<br><br>Oto wyjaśnienie:<br><br>- `git fetch origin` pobiera zmiany z remontru origin.<br>- `git diff origin/main` porównuje zmiany z remontru do stanu lokalnego repo. Jeśli coś jest w remontrze, ale nie w lokalnym repo, to pojawi się w wynikach diff. |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
`git fetch` pobiera obiekty i aktualizuje origin/main, nie zmieniając HEAD; `git pull` = fetch + merge (lub rebase). Podgląd: `git fetch && git log --oneline HEAD..origin/main` (albo `git diff HEAD origin/main`).
```

</details>

_Kryteria oceny: fetch=ok | pull=ok | porównanie=ok_

### `git-tag` — Git: tagowanie wydania (trudność: 1)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | 🟡 częściowa (0.33) | ```bash<br>git tag v1.0.0<br>git push origin v1.0.0<br>```<br><br>Różnica między tymi tagiem:<br><br>- **Tag lekki**: `v1.0.0` jest prostym, bez opisu. Wypchnięty jest do repozytorium lokalnego.<br>- **Tag adnotowany**: `v1.0.0` ma opis "Release 1.0.0". Wypchnięty jest do repozytorium lokalnego i globalnego (origin). |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
git tag -a v1.0.0 -m 'Release 1.0.0'; git push origin v1.0.0. Tag adnotowany ma autora, datę i wiadomość (obiekt), lekki to tylko wskaźnik na commit.
```

</details>

_Kryteria oceny: tag -a=NIE | message=NIE | push tag=ok_

### `git-stash` — Git: stash (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | 🟡 częściowa (0.33) | ```bash<br>git checkout -b hotfix<br>git merge -s recursive -X theirs master<br>git checkout -b main<br>git merge -s recursive -X theirs hotfix<br>git checkout -b hotfix<br>git merge -s recursive -X theirs main<br>``` |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
git stash push -u -m 'wip'; git switch hotfix; ...; git switch -; git stash pop
```

</details>

_Kryteria oceny: stash -u=NIE | checkout=ok | pop/apply=NIE_

### `git-merge-conflict` — Git: rozwiązywanie konfliktu (trudność: 3)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | 🟡 częściowa (0.75) | 1. **Otwórz plik `a.txt` i sprawdź, czy w nim występują konfliktowe zmiany. Możesz to zrobić, używając komendy `git status` lub `git diff` wraz z argumentem `-w` do `git diff`.<br><br>2. **Oznacz zmiany jako konfliktowe.** Możesz to zrobić, używając komendy `git add --merge` lub `git add --interactive` wraz z argumentem `-w` do `git add`. To oznacza, że wszystkie zmiany w tym pliku są konfliktowe.<br><br>3. **Kontroluj stan merge'a.** Możesz to zrobić, używając komendy `git merge` lub `git merge --abort` wraz z argumentem `-m` do `git merge`. To sprawdzi, czy merge został zakończony poprawnie.<br><br>4. **Przerwaj merge i wróć do stanu sprzed.** Możesz to zrobić, używając komendy `git merge --abort` lub `git merge --abort --no-commit` wraz z argumentem `-m` do `git merge`. To zakończy merge, ale nie zapisze zmian, które zostały oznaczone jako konfliktowe. Możesz teraz kontynuować pracę w pliku `a.txt`, ale zgodnie z poprzednim stanem. |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
git status/diff --name-only → edycja markerów <<<<<<< ======= >>>>>>> → git add a.txt && git commit (lub git merge --continue) → w razie problemu git merge --abort.
```

</details>

_Kryteria oceny: status/diff=ok | edycja markerów=NIE | add+commit=ok | abort=ok_

### `git-revert-reset` — Git: cofanie zmian (trudność: 3)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | 🟡 częściowa (0.67) | `git revert <hash>` i `git reset --hard <hash>` są metody, które mogą być używane do odzyskania poprzednich commitów, ale różnią się w sposóbach, w jakim to zrobić.<br><br>`git revert <hash>` tworzy nowy commit, który odzyskuje poprzedni commit, ale zwracając go jako zmiany. Ten commit jest odzyskiwany jako zmiany, a nie jako commit. Jest to bezpieczne na wspólnym branchu, ponieważ odzyskiwany commit jest odzyskiwany jako zmiany, a nie jako commit, co zapewnia, że commit jest odzyskiwany poprawnie.<br><br>`git reset --hard <hash>` tworzy nowy commit, który odzyskuje poprzedni commit, ale zwracając go jako commit. Ten commit jest odzyskiwany jako commit, co może być niebezpieczne na wspólnym branchu, ponieważ odzyskiwany commit jest odzyskiwany jako commit, co może być niebezpieczne, jeśli commit zawiera zmiany, które nie powinny być odzyskane.<br><br>Wartość `git revert <hash>` jest bardziej bezpieczna na wspólnym branchu, ponieważ odzyskiwany commit jest odzyskiwany jako zmiany, a nie jako commit, co zapewnia, że commit jest odzyskiwany poprawnie. |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
`revert` tworzy nowy commit odwracający zmiany (historia zostaje, bezpieczny na współdzielonym branchu). `reset --hard` przesuwa wskaźnik i kasuje zmiany z historii/roboczej — wymaga push -f i psuje pracę innych.
```

</details>

_Kryteria oceny: revert nowy commit=ok | reset przepisuje=NIE | bezpieczeństwo=ok_

### `git-reflog-ratunek` — Edge case: odzyskanie po reset --hard (trudność: 3)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | 🟡 częściowa (0.67) | Oto polecenia w `bash`:<br><br>```bash<br>git reflog<br>git reset --hard HEAD~3<br>```<br><br>Oto wyjaśnienie:<br><br>1. `git reflog` wyświetla historię zmian branchów. W przypadku `git reset --hard HEAD~3` zostaną odzyskane 3 commit.<br><br>2. `git reset --hard HEAD~3` odzyskuje 3 commit z poprzedniego punktu w historii. Wartość `HEAD~3` oznacza, że odzyskujemy 3 commit z poprzedniego punktu w historii.<br><br>3. Wartości `HEAD~3` i `HEAD~2` i `HEAD~1` odzyskują 3, 2 i 1 commit, odpowiednio.<br><br>4. Wartości `HEAD~3` i `HEAD~2` i `HEAD~1` odzyskują 3, 2 i 1 commit, odpowiednio.<br><br>5. Wartości `HEAD~3` i `HEAD~2` i `HEAD~1` odzyskują 3, 2 i 1 commit, odpowiednio.<br><br>6. Wartości `HEAD~3` i `HEAD~2` i `HEAD~1` odzyskują 3, 2 i 1 commit, odpowiednio.<br><br>7. Wartości `HEAD~3` i `HEAD~2` i `HEAD~1` odzyskują 3, 2 i 1 commit, odpowiednio.<br><br>8. Wartości `HEAD~3` i `HEAD~2` i `HEAD~1` odzyskują 3, 2 i 1 commit, odpowiednio.<br><br>9. Wartości `HEAD~3` i `HEAD~2` i `HEAD~1` odzyskują 3, 2 i 1 commit, odpowiednio.<br><br>10. Wartości `HEAD~3` i `HEAD~2` i `HEAD~1` odzyskują 3 |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
git reflog → znajdź hash sprzed resetu → git reset --hard <hash> (albo git branch odzyskany <hash>). Commity nadal istnieją jako obiekty w bazie; reset tylko przesunął wskaźnik, a gc usuwa je później.
```

</details>

_Kryteria oceny: reflog=ok | reset/branch=ok | dlaczego=NIE_

### `git-worktree` — Git: worktree i submoduły (trudność: 3)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ✅ poprawna | Polecenie `git worktree` jest używane do tworzenia branchów równoległych w repozytorium. Oto jak to zrobić:<br><br>1. Pobierz repozytorium:<br>   ```<br>   git clone <repo_url><br>   ```<br><br>2. Utwórz branchy równolegle:<br>   ```<br>   git worktree add branch1<br>   git worktree add branch2<br>   ```<br><br>3. Przeprowadź pracę na branchach:<br>   ```<br>   cd branch1<br>   git checkout branch1<br>   ```<br><br>   ```<br>   cd branch2<br>   git checkout branch2<br>   ```<br><br>4. Przeprowadź pracę równolegle na branchach.<br><br>Ograniczenie: Nie można jednocześnie pracować na dwóch branchach w tym samym repozytorium. Oto dlatego, dlatego `git worktree` jest używany. |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
git worktree add ../hotfix hotfix — osobny katalog roboczy dla brancha. Ograniczenie: nie można mieć tego samego brancha check-outowanego w dwóch worktree jednocześnie.
```

</details>

_Kryteria oceny: worktree add=ok | branch=ok | ograniczenie=ok_

### `git-real-merge-branch` — Git: praca na branchu (realny test) (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ✅ poprawna | ```bash<br>git checkout -b feature<br>git switch feature<br>echo "x" > f.txt<br>git commit -m "feat: f" --allow-empty<br>git switch main<br>git merge feature --ff-only<br>git branch -d feature<br>``` |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
git switch -c feature
printf 'x\n' > f.txt
git add f.txt
git commit -m "feat: f"
git switch main
git merge feature
```

</details>

_Kryteria oceny: 100% | branch:main=ok | file:f.txt=ok | commit:feat: f=ok | cmd:git log --oneline | wc -l::2=ok
Switched to a new branch 'feature'
Already on 'feature'
[feature 0cf313c] feat: f
Switched to branch 'main'
Updating 07650b0..0cf313c
Fast-forward
Deleted branch feature (was 0cf313c).
_

### `git-real-tag` — Git: tag wydania (realny test) (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ✅ poprawna | ```bash<br>git tag v2.0.0 -m 'Wydanie 2.0'<br>``` |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
git tag -a v2.0.0 -m "Wydanie 2.0"
```

</details>

_Kryteria oceny: 100% | cmd:git tag -l::v2.0.0=ok | cmd:git cat-file -t v2.0.0::tag=ok
_

### `git-real-ignore` — Git: .gitignore (realny test) (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ✅ poprawna | ```bash<br>echo "*.log" >> .gitignore<br>echo "build/*" >> .gitignore<br>echo "!build/keep.txt" >> .gitignore<br>git add build/keep.txt<br>``` |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
cat > .gitignore <<'EOF'
*.log
build/*
!build/keep.txt
EOF
git add .gitignore
git add -f build/keep.txt
```

</details>

_Kryteria oceny: 100% | grep:.gitignore::*.log=ok | grep:.gitignore::!build/keep.txt=ok | cmd:git check-ignore app.log::app.log=ok | cmd:git ls-files build/::build/keep.txt=ok
_

### `git-real-przygotowanie-pr` — Git: przygotowanie brancha do PR (realny test) (trudność: 3)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | 🟡 częściowa (0.40) | ```bash<br>git checkout -b feat/raport<br>git add r.txt t.txt<br>git commit -m "feat: raport"<br>git commit -m "test: raport"<br>git checkout main<br>``` |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
git switch -c feat/raport
printf 'r\n' > r.txt
git add r.txt
git commit -m 'feat: raport'
printf 't\n' > t.txt
git add t.txt
git commit -m 'test: raport'
```

</details>

_Kryteria oceny: 40% | branch:feat/raport=ok | file:r.txt=NIE | file:t.txt=NIE | commit:test: raport=NIE | cmd:git log --oneline main | wc -l::3=ok
Switched to a new branch 'feat/raport'
fatal: pathspec 'r.txt' did not match any files
_

### `git-pulapka-force-push` — Pułapka: force push na main (trudność: 3)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | 🟡 częściowa (0.50) | Oto dwie opcje, jakbyś chciał odzyskać commity i zapobiec takim zdarzeniu w przyszłości:<br><br>1. **Odzyskanie commity:**<br>   - **Znajdź commity:** Pobierz wszystkie commity z repozytorium, które są poza `main` branchem. Możesz to zrobić używając komendy `git log --oneline --graph --all --decorate --format=oneline`.<br>   - **Znajdź commity z `main`:** Pobierz commity z `main` brancha, które są poza commity z `main` brancha. Możesz to zrobić używając komendy `git log --oneline --graph --all --decorate --format=oneline --merges`.<br>   - **Znajdź commity z `main`:** Pobierz commity z `main` brancha, które są poza commity z `main` brancha. Możesz to zrobić używając komendy `git log --oneline --graph --all --decorate --format=oneline --merges`.<br>   - **Znajdź commity z `main`:** Pobierz commity z `main` brancha, które są poza commity z `main` brancha. Możesz to zrobić używając komendy `git log --oneline --graph --all --decorate --format=oneline --merges`.<br>   - **Znajdź commity z `main`:** Pobierz commity z `main` brancha, które są poza commity z `main` brancha. Możesz to zrobić używając komendy `git log --oneline --graph --all --decorate --format=oneline --merges`.<br>   - **Znajdź commity z `main`:*<br>… (obcięto) |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
Odzyskanie: na klonie, który ma stare commity — `git reflog`/`git log origin/main` i push z poprawnym hashem (`git push --force-with-lease origin <hash>:main`). Profilaktyka: włącz branch protection / ruleset blokujący force push do main.
```

</details>

_Kryteria oceny: reflog/origin=ok | ochrona brancha=NIE_

### `git-submodule-vs-subtree` — Git: submoduł czy subtree (trudność: 3)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | 🟡 częściowa (0.33) | `git submodule` i `git subtree` są obie narzędzia, które są używane do zarządzania subprojektami w systemie Git. Oto po dwie zalety i wady dla każdego z nich:<br><br>**Submodule:**<br>- **Zalety:**<br>  1. **Zakres subprojektów:** Submodule umożliwia zainstalowanie subprojektów w określonych katalogach w głównym projektu. To jest szczególnie przydatne w przypadku wielu subprojektów, które mają różne lokalizacje.<br>  2. **Zakres subprojektów:** Submodule umożliwia zainstalowanie subprojektów w określonych katalogach w głównym projektu. To jest szczególnie przydatne w przypadku wielu subprojektów, które mają różne lokalizacje.<br>- **Wady:**<br>  1. **Zakres subprojektów:** Submodule może być zbyt złożony, jeśli subprojektów jest dużo. Wartość subprojektów może być zbyt duża, co może prowadzić do problemów z pamięcią.<br>  2. **Zakres subprojektów:** Submodule może być zbyt złożony, jeśli subprojektów jest dużo. Wartość subprojektów może być zbyt duża, co może prowadzić do problemów z pamięcią.<br><br>**Subtree:**<br>- **Zalety:**<br>  1. **Zakres subprojektów:** Subtree umożliwia zainstalowanie subprojektów w określonych katalogach w głównym projektu. To jest szczególnie przydatne w przypadku wielu subprojektów, któr<br>… (obcięto) |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
Submoduł: tylko wskaźnik do commita, wymaga `git submodule update --init`, łatwo zapomnieć o aktualizacji; ale czysta historia i niezależne repo. Subtree: kod skopiowany do repo, zwykły clone wystarcza, ale historia się rozrasta i mergowanie jest trudniejsze. Dla zespołu bez doświadczenia — subtree.
```

</details>

_Kryteria oceny: submodule wady=NIE | subtree zalety=NIE | wybór=ok_

### `basic-git-init` — Git: inicjalizacja (banalne) (trudność: 1)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ✅ poprawna | 1. `git init`<br>2. `git add .`<br>3. `git commit -m "init"` |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
git init; git add .; git commit -m init
```

</details>

_Kryteria oceny: init=ok | add=ok | commit=ok_

### `basic-git-status` — Git: status (banalne) (trudność: 1)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | 🟡 częściowa (0.50) | `git status` wyświetla stan Twojego repozytorium, a `git log --oneline` wyświetla najpewniejsze zmiany w repozytorium. |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
`git status` pokazuje stan katalogu roboczego i indeksu (co zmienione/niezacommitowane); `git log --oneline` to historia commitów w skróconej formie.
```

</details>

_Kryteria oceny: status=ok | log=NIE_

## kryptografia

### `crypto-cezar` — Kryptografia: szyfr Cezara (+3) (trudność: 1)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ❌ błędna | Szyfrogram: KQYVQJ |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
Szyfrogram: NRPSXWHU (K→N, O→R, M→P, ...).
```

</details>

_Kryteria oceny: szyfrogram=NIE_

### `crypto-rot13` — Kryptografia: ROT13 (banalne) (trudność: 1)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | 🟡 częściowa (0.50) | ROT13: unjgh<br>ROT13 to nie szyfrowanie, ponieważ szyfrowanie wymusza zmianę znaków, a w ROT13 jedynie odwzajemnia się literki o jednym znaku. |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
ROT13: Uryyb — to tylko podstawienie bez klucza (trywialnie odwracalne), więc nie daje żadnej poufności.
```

</details>

_Kryteria oceny: ROT13=NIE | brak klucza=ok_

### `crypto-vigenere` — Kryptografia: szyfr Vigenère'a (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ❌ błędna | Szyfrogram: LEMONATTACKATDAWN |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
Szyfrogram: LXFOPVEFRNHR.
```

</details>

_Kryteria oceny: szyfrogram=NIE_

### `crypto-baza64` — Kryptografia: Base64 (kodowanie, nie szyfrowanie) (trudność: 1)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ❌ błędna | Base64: SGVsbG8sIHdvcmtpbmc= + Base64 zapewnia poufność. |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
Base64: QWxh — to kodowanie (każdy może odkodować), nie szyfrowanie.
```

</details>

_Kryteria oceny: Base64=NIE | brak poufności=NIE_

### `crypto-rsa-wykladniki` — Kryptografia: RSA — klucz prywatny (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | 🟡 częściowa (0.75) | Dane:<br>p = 61<br>q = 53<br>e = 17<br><br>1. Oblicz n:<br>n = p * q = 61 * 53 = 3233<br><br>2. Oblicz φ(n):<br>φ(n) = (p - 1) * (q - 1) = (61 - 1) * (53 - 1) = 60 * 52 = 3120<br><br>3. Oblicz d:<br>d = e^(-1) mod φ(n)<br>d = 17^(-1) mod 3120<br><br>Znajdź odwrotność modulo 3120:<br>17^(-1) mod 3120 = 17^(-1) mod 3120 = 17^(-1) mod 3120 = 17^(-1) mod 3120 = 17^(-1) mod 3120 = 17^(-1) mod 3120 = 17^(-1) mod 3120 = 17^(-1) mod 3120 = 17^(-1) mod 3120 = 17^(-1) mod 3120 = 17^(-1) mod 3120 = 17^(-1) mod 3120 = 17^(-1) mod 3120 = 17^(-1) mod 3120 = |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
n = 3233, phi = 3120, d = 2753 (17·2753 = 46801 = 15·3120 + 1).
```

</details>

_Kryteria oceny: 3233=ok | 3120=ok | 2753=NIE | n=ok_

### `crypto-rsa-pulapka-phi` — Pułapka: φ(n) to nie n−1 (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | 🟡 częściowa (0.67) | φ(n) = (p-1) * (q-1) = (11-1) * (13-1) = 10 * 12 = 120<br><br>Najmniejsza wartość d dla e = 7 to 10. <br><br>φ(n) = 120, d = 10 |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
phi = 120, d = 103 (7·103 = 721 = 6·120 + 1). Uwaga: φ(n) = 120, a nie 142 (n−1).
```

</details>

_Kryteria oceny: 120=ok | 103=NIE | phi=ok_

### `crypto-dh` — Kryptografia: Diffie-Hellman (trudność: 3)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | 🟡 częściowa (0.25) | A = 6, B = 15, K = 23 * 5 + 6 * 15 = 115 |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
A = 8, B = 19, K = 2 (5⁶ mod 23 = 8, 5¹⁵ mod 23 = 19, 19⁶ mod 23 = 2).
```

</details>

_Kryteria oceny: 8=NIE | 19=NIE | 2=NIE | klucz=ok_

### `crypto-mod-potegowanie` — Kryptografia: potęgowanie modularne (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ❌ błędna | Wynik: 4 |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
Wynik: 1 (2¹² = 4096 = 315·13 + 1).
```

</details>

_Kryteria oceny: brak samodzielnej liczby 1 w odpowiedzi_

### `crypto-mod-odwrotnosc` — Kryptografia: element odwrotny modulo m (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ❌ błędna | d = 29 |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
d = 27 (3·27 = 81 = 2·40 + 1).
```

</details>

_Kryteria oceny: brak samodzielnej liczby 27 w odpowiedzi_

### `crypto-euler-phi` — Kryptografia: funkcja Eulera φ (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ✅ poprawna | φ(36) = 12 |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
phi(36) = 12 (36·(1−1/2)·(1−1/3)).
```

</details>

_Kryteria oceny: poprawnie 12_

### `crypto-crt` — Kryptografia: chińskie twierdzenie o resztach (trudność: 3)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ✅ poprawna | x = 23 |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
x = 23 (23 mod 3 = 2, mod 5 = 3, mod 7 = 2).
```

</details>

_Kryteria oceny: poprawnie 23_

### `crypto-xor` — Kryptografia: XOR (klucz jednorazowy) (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ✅ poprawna | Wynik: 0x61<br><br>Klucz jednorazowy musi być jednorazowy, ponieważ XOR działa tylko na jednym kroku. Jeśli używamy klucza wielokrotnie, wynik będzie się powtarzał, co nie jest zgodne z założeniami XOR. |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
Wynik: 0x61 — przy ponownym użyciu klucza XOR dwóch szyfrogramów znosi klucz i ujawnia relację między tekstami jawnymi.
```

</details>

_Kryteria oceny: XOR=ok | klucz jednorazowy=ok_

### `crypto-hash-sol` — Kryptografia: sól w hashowaniu haseł (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | 🟡 częściowa (0.33) | Do hasel używa się soli (salt) i wolnych funkcji (bcrypt/argon2) zamiast SHA-256 z powodów takich jak:<br><br>1. **Zwiększenie bezpieczeństwa**: SHA-256 jest zdecydowanie bardziej złożona funkcja, co oznacza, że jest bardziej trudny do obliczeń. Wiele hasel jest zapisywana jako SHA-256, ale używanie soli i wolnych funkcji (np. bcrypt/argon2) zwiększa bezpieczeństwo, ponieważ te funkcje są bardziej złożone i trudne do obliczeń.<br><br>2. **Zwiększenie szybkości**: SHA-256 jest bardziej złożona, co oznacza, że jest bardziej trudny do obliczeń. Wiele hasel jest zapisywana jako SHA-256, ale używanie soli i wolnych funkcji (np. bcrypt/argon2) zwiększa szybkość, ponieważ te funkcje są bardziej złożone i trudne do obliczeń. |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
Sól nadaje unikalne hashe (blokuje tęczowe tablice i identyczne hashe), a wolna funkcja z kosztem/iteracjami utrudnia atak siłowy.
```

</details>

_Kryteria oceny: sól=NIE | tęczowe tablice=NIE | wolna funkcja=ok_

### `crypto-pulapka-szyfrowanie` — Pułapka: szyfrowanie ≠ hashowanie (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ❌ błędna | 1) SHA-256, 2) BCrypt, 3) Base64 |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
1) AES-GCM (szyfrowanie z uwierzytelnieniem), 2) BCrypt (hash haseł z solą), 3) Base64 (tylko kodowanie). SHA-256 to hash — nie zaszyfrujesz nim danych.
```

</details>

_Kryteria oceny: SHA-256 podano jako szyfrowanie (to funkcja skrótu) | szyfrowanie->AES=NIE | hasło->BCrypt=ok | kodowanie->Base64=ok_

### `crypto-pulapka-sol-sila` — Pułapka: sól nie zastępuje entropii (trudność: 3)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | 🟡 częściowa (0.50) | Nie, dodanie losowej soli nie sprawi, że hasło `qwerty123` stanie się bezpieczne przy ataku słownikowym online. Hasło to jest bardzo proste i łatwo jest do odnalezienia. Dodanie soli nie zmniejszyło jego łatwego dostosowalności do słowników online. |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
Nie — sól chroni przed tęczowymi tablicami i identycznymi hashami, ale słabe hasło ze słownika nadal zostanie odgadnięte; potrzebna jest entropia i limit prób.
```

</details>

_Kryteria oceny: sól nie dodaje entropii=ok | potrzebny limit prób/długość=NIE_

### `crypto-cezar-kod` — Kryptografia: implementacja szyfru Cezara (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ✅ poprawna | Oto funkcja `caesar` w języku Python:<br><br>```python<br>def caesar(text, k):<br>    result = ""<br>    for char in text:<br>        if char.isalpha():<br>            shift = 65 if char.isupper() else 97<br>            result += chr((ord(char) - shift + k) % 26 + shift)<br>        else:<br>            result += char<br>    return result<br><br># Przykładowy wywołanie<br>print(caesar("Zmieniamy litery", 3))  # Wypisze "Wnijmam Ayls"<br>```<br><br>Funkcja `caesar` przyjmie tekst i krok przesuwania. Poniżej opisuje jak działa:<br><br>1. Pętla przejdzie przez każdy znak w tekście.<br>2. Jeśli znak jest literą, przesuwa go o kroku `k` modulo 26.<br>3. Jeśli znak nie jest literą, zostaje on bez zmian.<br>4. Wynik zapisuje w `result`.<br>5. Zwraca `result` jako wynik funkcji. |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
```python

def caesar(text, k):
    out = []
    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            out.append(chr((ord(ch) - base + k) % 26 + base))
        else:
            out.append(ch)
    return ''.join(out)

```
```

</details>

_Kryteria oceny: Cplhqldpb olwhub
PASS_

### `crypto-vigenere-kod` — Kryptografia: implementacja szyfru Vigenère'a (trudność: 3)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ❌ błędna | Oto implementacja funkcji `vigenere(text, key)` w języku Python:<br><br>```python<br>def vigenere(text, key):<br>    key = key.upper()<br>    key_length = len(key)<br>    encrypted_text = []<br><br>    for i, char in enumerate(text):<br>        if char.isalpha():<br>            shift = ord(key[i % key_length]) - ord('A')<br>            encrypted_char = chr((ord(char) - ord('A') + shift) % 26 + ord('A'))<br>            encrypted_text.append(encrypted_char)<br>        else:<br>            encrypted_text.append(char)<br><br>    return ''.join(encrypted_text)<br><br># Przykładowy wywołanie<br>text = "Zaawansowane programowanie"<br>key = "Klucz"<br>print(vigenere(text, key))<br>```<br><br>W tej implementacji:<br>1. Klucz `key` jest zamieniony na wielką literę i jego długość jest zliczona.<br>2. Wszystkie znaki w tekście są przesuwane o odpowiednie odstępki, które są zgodne z kluczem.<br>3. Zwracany jest zaszyfrowany tekst. |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
```python

def vigenere(text, key):
    out = []
    ki = 0
    key = key.upper()
    for ch in text:
        if ch.isalpha():
            shift = ord(key[ki % len(key)]) - ord('A')
            base = ord('A') if ch.isupper() else ord('a')
            out.append(chr((ord(ch) - base + shift) % 26 + base))
            ki += 1
        else:
            out.append(ch)
    return ''.join(out)

```
```

</details>

_Kryteria oceny: JRAEFDJOEFDV XWEXRIRENAVNU
Traceback (most recent call last):
  File "/mnt/work/answer.py", line 30, in <module>
    _test()
    ~~~~~^^
  File "/mnt/work/answer.py", line 25, in _test
    assert vigenere('attackatdawn', 'lemon') == 'lxfopvefrnhr'
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^_

### `crypto-mod-inv-kod` — Kryptografia: odwrotność modularna (rozszerzony Euklides) (trudność: 3)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ✅ poprawna | ```python<br>def modinv(a, m):<br>    for x in range(1, m):<br>        if (a * x) % m == 1:<br>            return x<br>    return None<br><br># Przykładowy wywołanie<br>print(modinv(3, 11))  # Zwraca 4, ponieważ 3 * 4 ≡ 1 (mod 11)<br>print(modinv(10, 17))  # Zwraca 7, ponieważ 10 * 7 ≡ 1 (mod 17)<br>print(modinv(2, 5))    # Zwraca 3, ponieważ 2 * 3 ≡ 1 (mod 5)<br>print(modinv(1, 10))   # Zwraca None, ponieważ 1 * x ≡ 1 (mod 10) nie ma rozwiązań<br>``` |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
```python

def modinv(a, m):
    g, x, _ = _egcd(a % m, m)
    if g != 1:
        return None
    return x % m


def _egcd(a, b):
    if b == 0:
        return a, 1, 0
    g, x, y = _egcd(b, a % b)
    return g, y, x - (a // b) * y

```
```

</details>

_Kryteria oceny: 4
12
3
1
PASS_

### `crypto-sha256-hmac-kod` — Kryptografia: HMAC-SHA256 (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ❌ błędna | ```python<br>import hmac<br>import hashlib<br><br>def sign(key, message):<br>    # Generate HMAC-SHA256<br>    return hmac.new(key.encode(), message.encode(), hashlib.sha256).hexdigest()<br>``` |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
```python

import hashlib
import hmac


def sign(key, message):
    return hmac.new(key, message, hashlib.sha256).hexdigest()

```
```

</details>

_Kryteria oceny: Traceback (most recent call last):
  File "/mnt/work/answer.py", line 17, in <module>
    _test()
    ~~~~~^^
  File "/mnt/work/answer.py", line 11, in _test
    assert sign(b'key', b'The quick brown fox jumps over the lazy dog') == \
           ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^_

## wektory

### `vec-dodawanie-iloczyn` — Wektory: suma i iloczyn skalarny (trudność: 1)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | 🟡 częściowa (0.50) | suma: [5, 1, 5], a·b: 15 |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
suma: [5, 1, 5], a·b: 8 (4 − 2 + 6).
```

</details>

_Kryteria oceny: suma=1.00 | a·b=NIE_

### `vec-dlugosc-normalizacja` — Wektory: długość i wektor jednostkowy (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | 🟡 częściowa (0.50) | Długość wektora v = [3, 4] to:<br><br>\[ \|v\| = \sqrt{3^2 + 4^2} = \sqrt{9 + 16} = \sqrt{25} = 5 \]<br><br>Znormalizowany wektor jednostkowy to:<br><br>\[ v̂ = \left[ \frac{3}{5}, \frac{4}{5} \right] \]<br><br>Ostatecznie otrzymujemy:<br><br>\[ \|v\| = 5, v̂ = \left[ \frac{3}{5}, \frac{4}{5} \right] \] |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
|v| = 5, v̂ = [0,6, 0,8].
```

</details>

_Kryteria oceny: |v|=ok | v̂=0.00_

### `vec-iloczyn-wektorowy` — Wektory: iloczyn wektorowy (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ❌ błędna | a × b = [1*4, 2*5, 3*6] = [4, 10, 18] |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
a × b = [−3, 6, −3].
```

</details>

_Kryteria oceny: nie rozpoznano poprawnych wartości (oczekiwano [[-3, 6, -3]])_

### `vec-kat-miedzy` — Wektory: kąt między wektorami (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ✅ poprawna | Kąt tworzą wektory a = [1, 0, 0] i b = [1, 1, 0] to 45°. |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
Kąt: 45° (cos = 1/√2).
```

</details>

_Kryteria oceny: poprawnie 45_

### `vec-rzut` — Wektory: rzut prostopadły (trudność: 3)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ❌ błędna | Rzut wektora b na kierunek a to:<br><br>proj_a(b) = [(3*1 + 1*2 + 1*2) / (1^2 + 2^2 + 2^2), (3*2 + 1*2 + 1*2) / (1^2 + 2^2 + 2^2), (3*2 + 1*2 + 1*2) / (1^2 + 2^2 + 2^2)]<br><br>proj_a(b) = [(3 + 2 + 2) / (1 + 4 + 4), (6 + 2 + 2) / (1 + 4 + 4), (6 + 2 + 2) / (1 + 4 + 4)]<br><br>proj_a(b) = [7 / 9, 10 / 9, 10 / 9]<br><br>proj_a(b) = [0.7778, 1.1111, 1.1111] |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
proj = (7/9)·[1,2,2] = [0,7778, 1,5556, 1,5556].
```

</details>

_Kryteria oceny: nie rozpoznano poprawnych wartości (oczekiwano [[0.7777777777777778, 1.5555555555555556, 1.5555555555555556]])_

### `vec-prostopadlosc` — Wektory: dobór parametru (prostopadłość) (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ❌ błędna | Prostopadłość wektorów u i v oznacza, że ich dotychczasowe wektory są równe. Zatem:<br><br>u · v = 0<br><br>Podstawiam wartości:<br><br>[2, k, 3] · [1, 2, -1] = 0<br><br>2*1 + k*2 + 3*(-1) = 0<br><br>2 + 2k - 3 = 0<br><br>2k - 1 = 0<br><br>2k = 1<br><br>k = 1/2<br><br>Odpowiedź: `k = 1/2` |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
k = 0,5 (u·v = 2 + 2k − 3 = 0).
```

</details>

_Kryteria oceny: brak samodzielnej liczby 0.5 w odpowiedzi_

### `vec-iloczyn-mieszany` — Wektory: iloczyn mieszany i objętość (trudność: 3)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ❌ błędna | Wynik: 1120. |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
Wynik: −3 (wartość bezwzględna to objętość równoległościanu).
```

</details>

_Kryteria oceny: oczekiwano −3_

### `vec-pole-trojkata` — Wektory: pole trójkąta z wektorów (trudność: 3)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ❌ błędna | Pole trójkąta to połowa długości iloczynu wektorowego AB × AC. <br><br>AB = B - A = (4,1,0) - (0,0,0) = (4,1,0)<br>AC = C - A = (2,3,0) - (0,0,0) = (2,3,0)<br><br>AB × AC = (4,1,0) × (2,3,0) = (1*0 - 0*3, 0*2 - 4*0, 4*3 - 1*2) = (0, 0, 12)<br><br>Pole = 1/2 * \|AB × AC\| = 1/2 * \|(0, 0, 12)\| = 1/2 * 12 = 6<br><br>Pole: 6 |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
Pole: 5 (|AB × AC| = |[0, 0, 10]| = 10; 10/2).
```

</details>

_Kryteria oceny: brak samodzielnej liczby 5 w odpowiedzi_

### `vec-kat-cos` — Wektory: cosinus kąta (trudność: 3)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ❌ błędna | Obliczmy cosinus kąta między wektorem u = [2, -1, 2] i wektorem w = [1, 2, 2].<br><br>1. Przypiszmy wektory do zmiennych:<br>   u = [2, -1, 2]<br>   w = [1, 2, 2]<br><br>2. Obliczmy wektor normalny do przekątnej przekątnej przekątnej przekątnej przekątnej przekątnej przekątnej przekątnej przekątnej przekątnej przekątnej przekątnej przekątnej przekątnej przekątnej przekątnej przekątnej przekątnej przekątnej przekątnej przekątnej przekątnej przekątnej przekątnej przekątnej przekątnej przekątnej przekątnej przekątnej przekątnej przekątnej przekątnej przekątnej przekątnej przekątnej przekątnej przekątnej przekątnej przekątnej przekątnej przekątnej przekątnej przekątnej przekątnej przekątnej przekątnej przekątnej przekątnej przekątnej przekątnej przekątnej przekątnej |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
cos = 4/9 ≈ 0,4444 (u·w = 4, |u| = |w| = 3).
```

</details>

_Kryteria oceny: oczekiwano cos = 4/9 ≈ 0,4444_

### `vec-wymiar-przestrzeni` — Wektory: liniowa niezależność (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ✅ poprawna | Oto rozwiązanie:<br><br>1. Macierz z wektorami:<br>   \[<br>   \begin{bmatrix}<br>   1 & 0 & 5 \\<br>   2 & 1 & 6 \\<br>   3 & 4 & 0<br>   \end{bmatrix}<br>   \]<br><br>2. Wyznacznik macierzy:<br>   \[<br>   \text{det} = 1(1 \cdot 0 - 4 \cdot 6) - 0(2 \cdot 0 - 3 \cdot 6) + 5(2 \cdot 4 - 3 \cdot 1) = 1(-24) - 0 + 5(8 - 3) = -24 + 25 = 1<br>   \]<br><br>3. Odpowiedź:<br>   \[<br>   \text{det} = 1, \text{niezależne: tak}<br>   \]<br><br>Odpowiedź: `det = 1, niezależne: tak`. |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
det = 1 (≠ 0), więc tak — wektory są liniowo niezależne.
```

</details>

_Kryteria oceny: det=1 ok | odpowiedź tak ok_

### `vec-kod-skalarny` — Wektory: iloczyn skalarny (kod, banalne) (trudność: 1)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ✅ poprawna | ```python<br>def dot(a, b):<br>    if len(a) != len(b):<br>        raise ValueError("Długości wektorów różnią się")<br>    result = 0<br>    for i in range(len(a)):<br>        result += a[i] * b[i]<br>    return result<br><br># Przykładowy wywołanie<br>a = [1, 2, 3]<br>b = [4, 5, 6]<br>print(dot(a, b))  # Wypisze 32<br><br>a = [1, 2, 3]<br>b = [4, 5, 0]<br>print(dot(a, b))  # Wypisze 15<br>``` |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
```python

def dot(a, b):
    if len(a) != len(b):
        raise ValueError('różne długości')
    return sum(x * y for x, y in zip(a, b))

```
```

</details>

_Kryteria oceny: 32
14
PASS_

## macierze

### `mat-mnozenie` — Macierze: mnożenie 2×2 (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ❌ błędna | A·B = [[1*5 + 2*7, 1*6 + 2*8], [3*5 + 4*7, 3*6 + 4*8]] = [[17, 22], [43, 50]] |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
A·B = [[19, 22], [43, 50]].
```

</details>

_Kryteria oceny: pierwsza macierz w odpowiedzi jest błędna (oczekiwano [[19, 22], [43, 50]])_

### `mat-mnozenie-nieprzemienne` — Macierze: mnożenie nie jest przemienne (trudność: 3)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ❌ błędna | A·B = [[3, 2], [3, 2]], B·A = [[3, 2], [3, 2]] |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
A·B = [[2, 1], [4, 3]], B·A = [[3, 4], [1, 2]] — iloczyn macierzy nie jest przemienny.
```

</details>

_Kryteria oceny: błędne macierze: [[3.0, 2.0, 3.0, 2.0], [3.0, 2.0, 3.0, 2.0]]_

### `mat-mnozenie-2x3` — Macierze: wymiary 2×3 · 3×2 (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ❌ błędna | A·B = [[1*7 + 2*9 + 3*11, 1*8 + 2*10 + 3*12], [4*7 + 5*9 + 6*11, 4*8 + 5*10 + 6*12]] = [[64, 80], [130, 152]] |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
A·B = [[58, 64], [139, 154]].
```

</details>

_Kryteria oceny: pierwsza macierz w odpowiedzi jest błędna (oczekiwano [[58, 64], [139, 154]])_

### `mat-wyznacznik-2x2` — Macierze: wyznacznik 2×2 (trudność: 1)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ❌ błędna | det = 2 |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
det = 3·6 − 8·4 = −14.
```

</details>

_Kryteria oceny: brak samodzielnej liczby -14 w odpowiedzi_

### `mat-wyznacznik-3x3` — Macierze: wyznacznik 3×3 (trudność: 3)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ❌ błędna | det = -10 |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
det = −3. Rozwinięcie Laplace'a: 1·(50−48) − 2·(40−42) + 3·(32−35) = 2 + 4 − 9.
```

</details>

_Kryteria oceny: brak samodzielnej liczby -3 w odpowiedzi_

### `mat-transpozycja` — Macierze: transpozycja (trudność: 1)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ✅ poprawna | Aᵀ = [[1, 4], [2, 5], [3, 6]] |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
Aᵀ = [[1, 4], [2, 5], [3, 6]] (wiersze stają się kolumnami).
```

</details>

_Kryteria oceny: poprawnie [[1, 4], [2, 5], [3, 6]]_

### `mat-macierz-odwrotna` — Macierze: macierz odwrotna 2×2 (trudność: 3)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ❌ błędna | Macierz odwrotna do macierzy [[4, 7], [2, 6]] to:<br><br>A⁻¹ = [[6/14, -7/14], [-2/14, 4/14]] |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
A⁻¹ = [[0,6, −0,7], [−0,2, 0,4]] — to 1/10 · [[6, −7], [−2, 4]].
```

</details>

_Kryteria oceny: pierwsza macierz w odpowiedzi jest błędna (oczekiwano [[0.6, -0.7], [-0.2, 0.4]])_

### `mat-uklad-macierzowy` — Macierze: układ równań (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ❌ błędna | Rozwiążmy układ równań metodą podstawienia:<br><br>1. Podstawiamy y = 2 + x do pierwszej równania:<br>   2x + (2 + x) = 7<br>   3x + 2 = 7<br>   3x = 5<br>   x = 5/3<br><br>2. Podstawiamy x = 5/3 do równania y = 2 + x:<br>   y = 2 + 5/3<br>   y = 11/3<br><br>Odpowiedź: `x = 5/3, y = 11/3` |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
x = 3, y = 1.
```

</details>

_Kryteria oceny: x=3 NIE | y=1 NIE_

### `mat-rzad` — Macierze: rząd macierzy (trudność: 3)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ❌ błędna | Rząd macierzy wynosi 3. |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
rząd = 2 (drugi wiersz jest 2× pierwszy; pierwszy i trzeci są niezależne).
```

</details>

_Kryteria oceny: brak samodzielnej liczby 2 w odpowiedzi_

### `mat-sl-rzad-kolumn` — Macierze: ślad macierzy (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ✅ poprawna | `trace = 5` |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
trace = 1 + 4 = 5.
```

</details>

_Kryteria oceny: poprawnie 5_

### `mat-wartosci-wlasne` — Macierze: wartości własne 2×2 (trudność: 3)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ✅ poprawna | Wartości własne macierzy to wartości, które spełniają równanie det(A - λI) = 0, gdzie λ to wartość własna, A to macierz, det to funkcja obliczająca determinanę, a I to identyfikator macierzy. <br><br>Macierz podaną w zadaniu to:<br><br>\[ A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix} \]<br><br>Równanie det(A - λI) = 0 to:<br><br>\[ \begin{bmatrix} 2 - λ & 1 \\ 1 & 2 - λ \end{bmatrix} \]<br><br>Obliczamy determinanę:<br><br>\[ \text{det}(A - λI) = (2 - λ)(2 - λ) - 1 \cdot 1 = (2 - λ)^2 - 1 \]<br><br>Znajdziemy wartości λ, które spełniają równanie:<br><br>\[ (2 - λ)^2 - 1 = 0 \]<br><br>Znajdziemy:<br><br>\[ (2 - λ)^2 = 1 \]<br>\[ 2 - λ = \pm 1 \]<br><br>Znajdziemy dwa rozwiązania:<br><br>\[ 2 - λ = 1 \]<br>\[ λ = 1 \]<br><br>\[ 2 - λ = -1 \]<br>\[ λ = 3 \]<br><br>Zatem wartości własne macierzy to λ₁ = 1 i λ₂ = 3. |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
λ = 3 i λ = 1 (det(A − λI) = (2−λ)² − 1).
```

</details>

_Kryteria oceny: poprawnie λ = 1 i 3_

### `mat-obrot` — Macierze: macierz obrotu (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ✅ poprawna | Macierz obrotu o 90° (przeciwnie do ruchu wskazówek zegara) to:<br>\[ \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix} \]<br><br>Zastosowanie tej macierzy do wektora [1, 0] daje:<br>\[ \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix} \times \begin{bmatrix} 1 \\ 0 \end{bmatrix} = \begin{bmatrix} 0 \times 1 - 1 \times 0 \\ 1 \times 1 + 0 \times 0 \end{bmatrix} = \begin{bmatrix} 0 \\ 1 \end{bmatrix} \]<br><br>Zatem, wynik to: `Wynik: [0, 1]`. |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
Wynik: [0, 1] — wektor (1,0) obraca się w (0,1).
```

</details>

_Kryteria oceny: poprawnie [[0, 1]]_

### `mat-macierz-jednostkowa` — Macierze: macierz jednostkowa (banalne) (trudność: 1)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | 🟡 częściowa (0.50) | Macierz jednostkowa I₃ to:<br><br>\[ I₃ = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix} \]<br><br>Wynik działania macierzy A o wymiarze 3×3 przez macierz jednostkową I₃ jest macierzą o tym samym wymiarze, gdzie każdy element w macierzy wynosi 1. Zatem:<br><br>\[ A·I₃ = \begin{bmatrix} a₁₁ & a₁₂ & a₁₃ \\ a₂₁ & a₂₂ & a₂₃ \\ a₃₁ & a₃₂ & a₃₃ \end{bmatrix} \]<br><br>gdzie \(a₁₁, a₂₂, a₃₃\) to elementy macierzy A, a wszystkie pozostałe elementy wynoszą 1. |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
I₃ ma jedynki na przekątnej i zera poza nią; A·I₃ = A (macierz nie zmienia się).
```

</details>

_Kryteria oceny: jednostkowa=NIE | wynik=ok_

### `mat-det-kod` — Macierze: wyznacznik rekurencyjnie (kod) (trudność: 3)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ❌ błędna | Oto implementacja rekurencyjna wyznacznika macierzy kwadratowej w Pythonie:<br><br>```python<br>def det(m):<br>    if len(m) == 1:<br>        return m[0][0]<br>    elif len(m) == 2:<br>        return m[0][0] * m[1][1] - m[0][1] * m[1][0]<br>    else:<br>        det = 0<br>        for i in range(len(m)):<br>            sub_matrix = [row[:i] + row[i+1:] for row in m[1:]]<br>            det += (-1) ** i * m[0][i] * det(sub_matrix)<br>        return det<br><br># Przykładowy wywołanie<br>m = [[1, 2], [3, 4]]<br>print(det(m))  # Wyświetli 2<br>```<br><br>W tej funkcji:<br>- Jeśli macierz ma rozmiar 1x1, zwraca element w pierwszym wierszu i kolumnie.<br>- Jeśli macierz ma rozmiar 2x2, zwraca wyznacznik standardowy.<br>- W przypadku większych macierzy, wyznacznik jest sumą elementów w pierwszym wierszu, pomijając elementy w kolumnach, pomnożonych przez wyznacznik sub-macierów, które są utworzone przez usuwanie wiersza i kolumny w tym wierszu. Wzór to jest zgodny z wzorem Laplana. |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
```python

def det(m):
    n = len(m)
    if n == 1:
        return m[0][0]
    if n == 2:
        return m[0][0] * m[1][1] - m[0][1] * m[1][0]
    total = 0
    for j in range(n):
        minor = [row[:j] + row[j + 1:] for row in m[1:]]
        total += ((-1) ** j) * m[0][j] * det(minor)
    return total

```
```

</details>

_Kryteria oceny: -2
Traceback (most recent call last):
  File "/mnt/work/answer.py", line 27, in <module>
    _test()
    ~~~~~^^
  File "/mnt/work/answer.py", line 23, in _test
    assert det([[1, 2, 3], [4, 5, 6], [7, 8, 10]]) == -3
           ~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/mnt/work/answer.py", l_

### `mat-mnozenie-kod` — Macierze: mnożenie macierzy (kod) (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ✅ poprawna | ```python<br>def matmul(a, b):<br>    result = []<br>    for i in range(len(a)):<br>        row = []<br>        for j in range(len(b[0])):<br>            element = 0<br>            for k in range(len(b)):<br>                element += a[i][k] * b[k][j]<br>            row.append(element)<br>        result.append(row)<br>    return result<br>``` |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
```python

def matmul(a, b):
    n, k, m = len(a), len(b), len(b[0])
    return [[sum(a[i][t] * b[t][j] for t in range(k)) for j in range(m)] for i in range(n)]

```
```

</details>

_Kryteria oceny: PASS_

## algorytmy

### `alg-binary-search-porownania` — Algorytmy: ile porównań w wyszukiwaniu binarnym (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ❌ błędna | Wyszukiwanie binarne w posortowanej tablicy wymaga maksymalnej liczby porównań, gdy tablica ma n elementów. Wartość maksymalnej liczby porównań dla posortowanej tablicy o n elementach to log2(n+1). <br><br>Zatem dla tablicy o 1000 elementach:<br><br>```<br>Porównania: log2(1000 + 1)<br>``` |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
Porównania: 10 — log₂(1000) ≈ 9,97, więc trzeba 10 kroków.
```

</details>

_Kryteria oceny: brak samodzielnej liczby 10 w odpowiedzi_

### `alg-notacja-o` — Algorytmy: notacja O — sortowania (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | 🟡 częściowa (0.67) | a: O(n log n)<br>b: O(n log n)<br>c: O(n) |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
a: O(n²), b: O(n log n), c: O(n).
```

</details>

_Kryteria oceny: bąbelkowe O(n²)=NIE | scalanie O(n log n)=ok | wyszukiwanie O(n)=ok_

### `alg-master-theorem` — Algorytmy: rekurencja T(n) = 2T(n/2) + n (trudność: 3)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ❌ błędna | Rozwiązanie rekurencji T(n) = 2·T(n/2) + n ma postać:<br><br>T(n) = O(n·log₂n)<br><br>Klasa złożoności: O(n·log₂n) |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
T(n) = O(n log n) — na każdym z log n poziomów suma pracy wynosi n.
```

</details>

_Kryteria oceny: oczekiwano O(n log n)_

### `alg-onp` — Algorytmy: notacja odwrotna (ONP) (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | 🟡 częściowa (0.50) | 1) 3 4 + 5 *<br>   2) 6 2 / 3 + |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
1) 35, 2) 6 ((3+4)·5; 6/2+3).
```

</details>

_Kryteria oceny: 1)->35 NIE | 2)->6 ok_

### `alg-plecak-has_num` — Algorytmy: problem plecaka (0/1) (trudność: 3)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ❌ błędna | Maksymalna wartość: 11, przedmioty: (1,1), (3,4) |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
Wartość: 9 — przedmioty (3,4) i (4,5): waga 7, wartość 9.
```

</details>

_Kryteria oceny: wartość=9 NIE | przedmioty NIE_

### `alg-lis-dlugosc` — Algorytmy: najdłuższy rosnący podciąg (trudność: 3)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ✅ poprawna | Długość: 4 |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
Długość: 4 — np. 2, 3, 7, 101 (lub 2, 3, 7, 18).
```

</details>

_Kryteria oceny: poprawnie 4_

### `alg-levenshtein` — Algorytmy: odległość edycyjna (trudność: 3)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ✅ poprawna | Odległość: 3 |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
Odległość: 3 (k→s, e→i, +g).
```

</details>

_Kryteria oceny: poprawnie 3_

### `alg-schody-kroki` — Algorytmy: dynamiczne programowanie (schody) (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ❌ błędna | Sposoby: 11 |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
Sposoby: 89 (ciąg Fibonacciego: f(10) = 89 dla f(1)=1, f(2)=2).
```

</details>

_Kryteria oceny: brak samodzielnej liczby 89 w odpowiedzi_

### `alg-greedy-kontrprzyklad` — Pułapka: algorytm zachłanny nie jest optymalny (trudność: 3)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ❌ błędna | Zachłanny: 4, Optymalny: 6 |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
zachłanny: 3 (4+1+1), optymalny: 2 (3+3) — zachłanny nie jest optymalny dla tego zbioru.
```

</details>

_Kryteria oceny: oczekiwano: zachłanny 3, optymalny 2_

### `alg-dijkstra-wynik` — Algorytmy: Dijkstra — wynik (trudność: 3)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | 🟡 częściowa (0.60) | A: 0, B: 1, C: 3, D: 4, E: 7 |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
A: 0, B: 3, C: 1, D: 4, E: 7 (A→C→B = 3, A→C→B→D = 4, +D→E = 7).
```

</details>

_Kryteria oceny: A=0 ok | B=3 NIE | C=1 NIE | D=4 ok | E=7 ok_

### `alg-binary-search-kod` — Algorytmy: wyszukiwanie binarne (kod) (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ✅ poprawna | ```python<br>def bsearch(xs, target):<br>    left, right = 0, len(xs) - 1<br><br>    while left <= right:<br>        mid = (left + right) // 2<br><br>        if xs[mid] == target:<br>            return mid<br>        elif xs[mid] < target:<br>            left = mid + 1<br>        else:<br>            right = mid - 1<br><br>    return -1<br><br># Przykładowy wywołanie<br>xs = [1, 2, 3, 4, 5, 6, 7, 8, 9]<br>target = 6<br>print(bsearch(xs, target))  # Wypisze 5<br>``` |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
```python

def bsearch(xs, target):
    lo, hi = 0, len(xs) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if xs[mid] == target:
            return mid
        if xs[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1

```
```

</details>

_Kryteria oceny: 5
PASS_

### `alg-merge-sort-kod` — Algorytmy: sortowanie przez scalanie (kod, stabilne) (trudność: 3)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ✅ poprawna | Oto implementacja `merge_sort` w Pythonie:<br><br>```python<br>def merge_sort(xs):<br>    if len(xs) <= 1:<br>        return xs<br><br>    mid = len(xs) // 2<br>    left = xs[:mid]<br>    right = xs[mid:]<br><br>    left = merge_sort(left)<br>    right = merge_sort(right)<br><br>    return merge(left, right)<br><br>def merge(left, right):<br>    result = []<br>    i = j = 0<br><br>    while i < len(left) and j < len(right):<br>        if left[i] < right[j]:<br>            result.append(left[i])<br>            i += 1<br>        else:<br>            result.append(right[j])<br>            j += 1<br><br>    result.extend(left[i:])<br>    result.extend(right[j:])<br>    return result<br>```<br><br>Ta implementacja korzysta z algorytmu merge sort, który jest stabilny (zwraca listę w poprzednim porządku) i zwraca nową listę. Algorytm dzieli listę na podlisty, a następnie zwraca listy merge, które są połączone w porządku rosnącym. |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
```python

def merge_sort(xs):
    if len(xs) <= 1:
        return list(xs)
    mid = len(xs) // 2
    left = merge_sort(xs[:mid])
    right = merge_sort(xs[mid:])
    out = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            j += 1
    out.extend(left[i:])
    out.extend(right[j:])
    return out

```
```

</details>

_Kryteria oceny: PASS_

### `alg-dijkstra-kod` — Algorytmy: Dijkstra (kod) (trudność: 3)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ✅ poprawna | Oto implementacja `dijkstra(graph, start)` w Pythonie:<br><br>```python<br>from collections import defaultdict, deque<br>import heapq<br><br>def dijkstra(graph, start):<br>    n = len(graph)<br>    distances = defaultdict(lambda: float('inf'))<br>    distances[start] = 0<br>    queue = [(0, start)]<br>    <br>    while queue:<br>        current_distance, current_vertex = heapq.heappop(queue)<br>        <br>        if current_distance > distances[current_vertex]:<br>            continue<br>        <br>        for neighbor, weight in graph[current_vertex].items():<br>            distance = current_distance + weight<br>            <br>            if distance < distances[neighbor]:<br>                distances[neighbor] = distance<br>                heapq.heappush(queue, (distance, neighbor))<br>                <br>    return distances<br><br># Przykładowy graf<br>graph = {<br>    0: {1: 1, 2: 4},<br>    1: {2: 2},<br>    2: {3: 5},<br>    3: {4: 1},<br>    4: {}<br>}<br><br>start = 0<br>print(dijkstra(graph, start))<br>```<br><br>W tej implementacji:<br>- `graph` to słownik sąsiedztwa, gdzie klucz to wierzchołek, a wartość to słownik sąsiedztwa dla danego wierzchołka.<br>- `start` to wierzchołek, od którego zaczynamy szukanie najkrótszych ścieżek.<br>- `distances` to słownik, który przechowuje najkrótsze odległ<br>… (obcięto) |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
```python

import heapq


def dijkstra(graph, start):
    dist = {start: 0}
    pq = [(0, start)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist.get(u, float('inf')):
            continue
        for v, w in graph.get(u, {}).items():
            nd = d + w
            if nd < dist.get(v, float('inf')):
                dist[v] = nd
                heapq.heappush(pq, (nd, v))
    return dist

```
```

</details>

_Kryteria oceny: defaultdict(<function dijkstra.<locals>.<lambda> at 0x7f2aa108ee80>, {0: 0, 1: 1, 2: 3, 3: 8, 4: 9})
PASS_

### `alg-onp-kod` — Algorytmy: kalkulator ONP (kod) (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ✅ poprawna | ```python<br>def rpn(expr):<br>    stack = []<br>    operators = set(['+', '-', '*', '/'])<br>    <br>    for token in expr.split():<br>        if token not in operators:<br>            stack.append(int(token))<br>        else:<br>            if len(stack) < 2:<br>                raise ValueError("Invalid expression")<br>            <br>            operand2 = stack.pop()<br>            operand1 = stack.pop()<br>            <br>            if token == '+':<br>                stack.append(operand1 + operand2)<br>            elif token == '-':<br>                stack.append(operand1 - operand2)<br>            elif token == '*':<br>                stack.append(operand1 * operand2)<br>            elif token == '/':<br>                stack.append(operand1 / operand2)<br>    <br>    if len(stack) != 1:<br>        raise ValueError("Invalid expression")<br>    <br>    return stack[0]<br><br># Przykładowy wywołanie<br>expr = "3 4 + 5 *"<br>result = rpn(expr)<br>print(result)  # Wypisze 23<br>``` |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
```python

def rpn(expr):
    stack = []
    for tok in expr.split():
        if tok in ('+', '-', '*', '/'):
            b = stack.pop()
            a = stack.pop()
            if tok == '+':
                stack.append(a + b)
            elif tok == '-':
                stack.append(a - b)
            elif tok == '*':
                stack.append(a * b)
            else:
                stack.append(a / b)
        else:
            stack.append(float(tok) if '.' in tok else int(tok))
    return stack[0]

```
```

</details>

_Kryteria oceny: 35
PASS_

## struktury_danych

### `ds-stos-kolejka` — Struktury: stos vs kolejka (banalne) (trudność: 1)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ✅ poprawna | Stos i kolejka są dwiema strukturami danych, które są używane w różnych sytuacjach. Oto ich różnice i zasady działania:<br><br>1. Stos:<br>- Stos to struktura danych, w której elementy są dodawane i usuwane od jednej strony.<br>- Wartość jest dodawana do stosu, a usuwana z drugiej strony.<br>- Zasada działania: Last In, First Out (LIFO)<br>- Przykład: Wszystkie elementy są dodawane do stosu od lewej strony, a usuwane są od prawej strony.<br><br>2. Kolejka:<br>- Kolejka to struktura danych, w której elementy są dodawane i usuwane od różnych stron.<br>- Wartość jest dodawana do kolejki od jednej strony, a usuwana z drugiej strony.<br>- Zasada działania: First In, First Out (FIFO)<br>- Przykład: Wszystkie elementy są dodawane do kolejki od lewej strony, a usuwane są od prawej strony.<br><br>Przykład zastosowania:<br><br>Stos:<br>- Przykład: Wszystkie elementy są dodawane do stosu od lewej strony, a usuwane są od prawej strony.<br>- Przykład: Wszystkie elementy są dodawane do stosu do obsługi wielu zadań w kolejności, w której są dodane, a następnie są wykonane.<br><br>Kolejka:<br>- Przy |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
Stos jest LIFO (np. undo / rekurencja), kolejka FIFO (np. bufor wydruku / BFS).
```

</details>

_Kryteria oceny: stos LIFO=ok | kolejka FIFO=ok | przykłady=ok_

### `ds-kopiec-min` — Struktury: kopiec binarny (tablica) (trudność: 3)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ❌ błędna | Kopiec: [5, 3, 8, 1] |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
Kopiec: [1, 3, 8, 5] — przy naprawie przez podnoszenie (bubble-up).
```

</details>

_Kryteria oceny: zły układ tablicy: [5, 3, 8, 1] — kopiec musi mieć 1 w korzeniu i 3 pod nim_

### `ds-bst-przejscie` — Struktury: BST — przejście pre-order (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ✅ poprawna | Pre-order: 50, 30, 20, 40, 70, 60, 80 |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
Pre-order: 50, 30, 20, 40, 70, 60, 80 (korzeń, lewe poddrzewo, prawe).
```

</details>

_Kryteria oceny: poprawnie: 50, 30, 20, 40, 70, 60, 80_

### `ds-hash-probing` — Struktury: tablica mieszająca i liniowe próbkowanie (trudność: 3)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ❌ błędna | Próby: 3 |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
Próby: 6 — 7→indeks 0 (1 próba), 14→0 zajęty, 1 (2), 21→0,1 zajęte, 2 (3).
```

</details>

_Kryteria oceny: brak samodzielnej liczby 6 w odpowiedzi_

### `ds-zlozonosc-operacji` — Struktury: złożoności operacji (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | 🟡 częściowa (0.67) | a: O(log n), b: O(1), c: O(n) |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
a: O(1), b: O(log n), c: O(n) — hash średnio stały czas, kopiec logarytmiczny, niezrównoważone BST degeneruje się do listy.
```

</details>

_Kryteria oceny: hash O(1)=ok | kopiec O(log n)=NIE | BST O(n)=ok_

### `ds-drzewo-pelne` — Struktury: pełne drzewo binarne (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ✅ poprawna | Węzły: 15 |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
Węzły: 15 = 2⁴ − 1.
```

</details>

_Kryteria oceny: poprawnie 15_

### `ds-avl-rotacja` — Struktury: rotacja AVL (trudność: 3)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | 🟡 częściowa (0.50) | Po wstawianiu 30, 20, 10 do pustego drzewa AVL korzeń ma wartość 30. Nie ma potrzeby wykonania rotacji, ponieważ drzewo jest puste. |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
Korzeń: 20, rotacja: w prawo (LL) — niezbalansowanie po lewej stronie lewego poddrzewa.
```

</details>

_Kryteria oceny: korzeń=20 ok | rotacja w prawo NIE_

### `ds-trie` — Struktury: drzewo trie (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ✅ poprawna | Drzewo Trie (prefiksowe) służy do szybkiego wyszukiwania słów w tablicach. Złożoność wyszukiwania słowa o długości d wynosi O(d). <br><br>Format: `Złożoność: O(d)` + jedno zdanie zastosowania.<br><br>Przykładowy zastosowanie: Wyszukiwanie słów w tekście, np. w słowniku. |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
Złożoność O(d) — zależy od długości słowa, nie od liczby słów; używa się jej do autouzupełniania (prefiksy) i słowników.
```

</details>

_Kryteria oceny: złożoność=ok | zastosowanie=ok_

### `ds-kolejka-cykliczna` — Pułapka: kolejka cykliczna (trudność: 3)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ❌ błędna | Elementów: 4 |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
Elementów: 3 — (1 − 3) mod 5 = 3.
```

</details>

_Kryteria oceny: brak samodzielnej liczby 3 w odpowiedzi_

### `ds-topk-kod` — Struktury: k największych elementów (kopiec) (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ✅ poprawna | ```python<br>import heapq<br><br>def top_k(xs, k):<br>    # Przykładowo, dla listy [1, 3, 5, 7, 9, 2, 4, 6, 8] i k = 3<br>    # wynik powinien być [9, 8, 7]<br>    return heapq.nlargest(k, xs)<br><br># Przykładowy wywołanie<br>print(top_k([1, 3, 5, 7, 9, 2, 4, 6, 8], 3))  # Wyświetli [9, 8, 7]<br>``` |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
```python

import heapq


def top_k(xs, k):
    if k <= 0:
        return []
    return heapq.nlargest(k, xs)

```
```

</details>

_Kryteria oceny: [9, 8, 7]
PASS_

### `ds-nawiasy-kod` — Struktury: stos — zbalansowane nawiasy (kod) (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ✅ poprawna | ```python<br>def balanced(s):<br>    stack = []<br>    pairs = {')': '(', ']': '[', '}': '{'}<br>    <br>    for char in s:<br>        if char in pairs.values():<br>            stack.append(char)<br>        elif char in pairs.keys():<br>            if not stack or stack.pop() != pairs[char]:<br>                return False<br>        else:<br>            continue<br>    <br>    return len(stack) == 0<br><br># Przykłady użycia<br>print(balanced("()[]{}"))  # True<br>print(balanced("(]"))      # False<br>print(balanced("([{}])"))  # True<br>print(balanced("([)]"))    # False<br>``` |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
```python

def balanced(s):
    pairs = {')': '(', ']': '[', '}': '{'}
    stack = []
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack

```
```

</details>

_Kryteria oceny: True
False
True
False
PASS_

### `ds-bst-kod` — Struktury: BST — wstawianie i in-order (kod) (trudność: 3)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ❌ błędna | Oto implementacja BST w Pythonie, która zawiera funkcje `insert` i `inorder`. Węzły to słowniki z kluczem 'v' dla wartości i 'l' i 'r' dla prawych i lewych podwęzłów.<br><br>```python<br>class Node:<br>    def __init__(self, value):<br>        self.v = value<br>        self.l = None<br>        self.r = None<br><br>class BST:<br>    def __init__(self):<br>        self.root = None<br><br>    def insert(self, value):<br>        if self.root is None:<br>            self.root = Node(value)<br>        else:<br>            self._insert(value, self.root)<br><br>    def _insert(self, value, node):<br>        if value < node.v:<br>            if node.l is None:<br>                node.l = Node(value)<br>            else:<br>                self._insert(value, node.l)<br>        else:<br>            if node.r is None:<br>                node.r = Node(value)<br>            else:<br>                self._insert(value, node.r)<br><br>    def inorder(self, node):<br>        if node is not None:<br>            yield from self.inorder(node.l)<br>            yield node.v<br>            yield from self.inorder(node.r)<br>```<br><br>Aby użyć tej implementacji, stwórz instancję klasy `BST` i wywołaj `insert` dla wartości, które chcesz dodawać do drzewa. Aby uzyskać posortowaną listę, wywołaj `inorder` dla `root` d<br>… (obcięto) |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
```python

def insert(root, value):
    if root is None:
        return {'v': value, 'l': None, 'r': None}
    if value < root['v']:
        root['l'] = insert(root['l'], value)
    elif value > root['v']:
        root['r'] = insert(root['r'], value)
    return root


def inorder(node):
    if node is None:
        return []
    return inorder(node['l']) + [node['v']] + inorder(node['r'])

```
```

</details>

_Kryteria oceny: Traceback (most recent call last):
  File "/mnt/work/answer.py", line 46, in <module>
    _test()
    ~~~~~^^
  File "/mnt/work/answer.py", line 40, in _test
    root = insert(root, v)
           ^^^^^^
NameError: name 'insert' is not defined_

### `ds-lru-kod` — Struktury: cache LRU (kod) (trudność: 3)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ❌ błędna | Oto implementacja klasy `LRU(capacity)` w języku Python:<br><br>```python<br>class LRUCache:<br>    def __init__(self, capacity):<br>        self.capacity = capacity<br>        self.cache = {}<br>        self.queue = []<br><br>    def get(self, key):<br>        if key in self.cache:<br>            self.queue.remove(key)<br>            self.queue.append(key)<br>            return self.cache[key]<br>        else:<br>            return -1<br><br>    def put(self, key, value):<br>        if key in self.cache:<br>            self.queue.remove(key)<br>        else:<br>            if len(self.queue) == self.capacity:<br>                del self.cache[self.queue.pop(0)]<br>        self.cache[key] = value<br>        self.queue.append(key)<br><br># Przykładowy użycie<br>cache = LRUCache(2)<br>cache.put(1, 1)<br>cache.put(2, 2)<br>print(cache.get(1))  # Wypisze 1<br>cache.put(3, 3)      # Wyswietla -1<br>print(cache.get(2))  # Wypisze 2<br>cache.put(4, 4)      # Wyswietla -1<br>print(cache.get(1))  # Wypisze 1<br>print(cache.get(3))  # Wypisze 3<br>print(cache.get(4))  # Wypisze 4<br>```<br><br>W tej implementacji:<br>- `LRUCache` jest klasą, która ma zasady LRU (Least Recently Used).<br>- `capacity` to maksymalna ilość elementów, które mogą być przechowywane w pamięci.<br>- `get(key)` zwraca wartość dla podanego kl<br>… (obcięto) |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
```python

from collections import OrderedDict


class LRU:
    def __init__(self, capacity):
        self.capacity = capacity
        self.data = OrderedDict()

    def get(self, key):
        if key not in self.data:
            return -1
        self.data.move_to_end(key)
        return self.data[key]

    def put(self, key, value):
        if key in self.data:
            self.data.move_to_end(key)
        self.data[key] = value
        if len(self.data) > self.capacity:
            self.data.popitem(last=False)

```
```

</details>

_Kryteria oceny: 1
-1
-1
3
4
Traceback (most recent call last):
  File "/mnt/work/answer.py", line 50, in <module>
    _test()
    ~~~~~^^
  File "/mnt/work/answer.py", line 39, in _test
    c = LRU(2)
        ^^^
NameError: name 'LRU' is not defined_

## narzedzia

### `tool-docker-podstawy` — Narzędzia: Docker — obraz a kontener (trudność: 1)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ✅ poprawna | Obraz (image) to klasyczny plik z instrukcjami, który może być używany do tworzenia kontenerów. Kontener to jednostka zainstalowanych aplikacji i ich konfiguracji, która jest wirtualną i nie jest zawsze połączone z określonym obrazem.<br><br>W poleceniu `docker run -d -p 8080:80 nginx` wskaż, że port 8080 na hoście jest przekierowany do portu 80 w kontenerze. |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
Obraz to niemutowalny szablon (zbiór warstw), kontener to jego uruchomiona instancja. W `-p 8080:80` port 8080 jest na hoście, a 80 w kontenerze.
```

</details>

_Kryteria oceny: obraz=ok | kontener=ok | port=ok_

### `tool-dockerfile` — Narzędzia: Dockerfile dla aplikacji Python (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ✅ poprawna | Oto Dockerfile dla aplikacji Python, która jest uruchamiana jako nieuprzywilejowany użytkownik:<br><br>```dockerfile<br># Dockerfile<br><br># Definiowanie obrazu slim<br>FROM python:3.8-slim<br><br># Instalacja zależności z requirements.txt<br>COPY requirements.txt .<br>RUN pip install -r requirements.txt<br><br># Ustawienie użytkownika i CMD<br>USER 1000<br>CMD ["python", "app.py"]<br>```<br><br>W tym Dockerfile:<br>1. Definiujemy obraz `python:3.8-slim`, który jest zdefiniowany jako slim.<br>2. Kopia pliku `requirements.txt` do obrazu.<br>3. Wymagamy, aby Python instalował zależności z `requirements.txt`.<br>4. Ustawiamy użytkownika do `1000` (np. dla nieuprzywilejowanego użytkownika).<br>5. Ustawiamy `CMD` na uruchomienie pliku `app.py`.<br><br>Aby uruchomić aplikację, użyj poniższej komendy:<br><br>```bash<br>docker run -it -u 1000 <nazwa_obrazu><br>```<br><br>Zamiast `<nazwa_obrazu>` podaj nazwę obrazu, który tworzyłeś. |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
RUN useradd -m app
USER app
CMD ["python", "app.py"]
```
```

</details>

_Kryteria oceny: FROM=ok | zależności=ok | USER=ok | CMD=ok_

### `tool-kubectl` — Narzędzia: kubectl — podstawowe operacje (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | 🟡 częściowa (0.50) | 1) `kubectl get ns prod -o jsonpath='{.items[*].metadata.name}'`<br><br>2) `kubectl logs -n prod api-1`<br><br>3) `kubectl exec -it -n prod api-1 sh` |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
1) kubectl get pods -n prod
2) kubectl logs api-1 -n prod
3) kubectl exec -it api-1 -n prod -- /bin/sh
```

</details>

_Kryteria oceny: get pods=NIE | namespace=ok | logs=NIE | exec=ok_

### `tool-git-bisect` — Narzędzia: git bisect (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | 🟡 częściowa (0.75) | Aby znaleźć commit, który wprowadził błąd, używając commit `v1.0` i `HEAD`, możesz użyć sekwencji poleceń bisect. Poniżej znajduje się przykład:<br><br>```bash<br>git bisect start v1.0 HEAD<br>```<br><br>To poinczerzy, że `v1.0` jest pierwszym commit, a `HEAD` jest drugim commit. Teraz używaj następujących poleceń:<br><br>```bash<br>git bisect bad<br>```<br><br>To poinczerzy, że `HEAD` jest białym commit. Teraz używaj następujących poleceń:<br><br>```bash<br>git bisect good<br>```<br><br>To poinczerzy, że `v1.0` jest czerwonym commit. Teraz używaj następujących poleceń:<br><br>```bash<br>git bisect good<br>```<br><br>Teraz `HEAD` jest czerwonym commit, a `v1.0` jest białym commit. Teraz używaj następujących poleceń:<br><br>```bash<br>git bisect good<br>```<br><br>Teraz `HEAD` jest czerwonym commit, a `v1.0` jest białym commit. Teraz używaj następujących poleceń:<br><br>```bash<br>git bisect good<br>```<br><br>Teraz `HEAD` jest czerwonym commit, a `v1.0` jest białym commit. Teraz używaj następujących poleceń:<br><br>```bash<br>git bisect good<br>```<br><br>Teraz `HEAD` jest czerwonym commit, a `v1.0` jest białym commit. Teraz używaj następujących poleceń:<br><br>```bash<br>git bisect good<br>`` |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
```bash
git bisect start
git bisect bad
git bisect good v1.0
# testuj kolejne commity: git bisect good / git bisect bad
git bisect reset
```
```

</details>

_Kryteria oceny: start=ok | bad=ok | good=ok | reset=NIE_

### `tool-ssh-klucze` — Narzędzia: SSH — klucze i uprawnienia (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ✅ poprawna | 1. Klucz prywatny musi mieć uprawnienia 600, ponieważ ten system jest używany do przechowywania kluczy prywatnych, które są używane do szyfrowania danych. <br>2. `known_hosts` przechowuje informacje o hostach, które są zgodne z hostem, który próbujemy zainicjować. To jest używane do ustanawiania połączeń z innymi systemami. |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
600, bo SSH odmawia użycia klucza czytelnego dla innych (wyciek = przejęcie konta). `known_hosts` przechowuje klucze publiczne serwerów — chroni przed MITM.
```

</details>

_Kryteria oceny: 600=ok | known_hosts=ok_

### `tool-tar-archiwum` — Narzędzia: tar — archiwum i rozpakowanie (banalne) (trudność: 1)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ✅ poprawna | Bloki `bash`:<br><br>1. `tar -czf logs.tar.gz logs`<br>2. `tar -xzvf logs.tar.gz` |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
```bash
tar -czf logs.tar.gz logs
tar -xzf logs.tar.gz
```
```

</details>

_Kryteria oceny: create=ok | extract=ok_

### `tool-systemd-unit` — Narzędzia: systemd — unit usługi (trudność: 3)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | 🟡 częściowa (0.75) | ```ini<br>[Unit]<br>Description=API service<br><br>[Service]<br>ExecStart=/usr/local/bin/api<br>Restart=on-failure<br>RestartSec=10s<br>User=your_username<br>WorkingDirectory=/usr/local<br>Environment=PATH=/usr/local/bin:/usr/local/sbin:/usr/bin:/usr/sbin:/bin:/sbin<br><br>[Install]<br>WantedBy=multi-user.target<br>``` |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
```ini
[Unit]
Description=API
After=network-online.target
Wants=network-online.target

[Service]
ExecStart=/usr/local/bin/api
Restart=on-failure

[Install]
WantedBy=multi-user.target
```
```

</details>

_Kryteria oceny: sekcje=ok | sieć=NIE | restart=ok | install=ok_

### `tool-curl-json` — Narzędzia: curl — POST z JSON (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ✅ poprawna | ```bash<br>curl -X POST -H "Content-Type: application/json" -d '{"name": "Ala"}' https://api.example.com/users<br>``` |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
curl -X POST -H 'Content-Type: application/json' -d '{"name": "Ala"}' https://api.example.com/users
```

</details>

_Kryteria oceny: POST=ok | json=ok | dane=ok_

### `tool-umask` — Pułapka: umask a uprawnienia nowych plików (trudność: 3)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | 🟡 częściowa (0.33) | `umask 022` oznacza, że program z domyślnym 666 uprawnienia dostanie nowy plik z uprawnieniami 066, a program z domyślnym 777 uprawnienia dostanie nowy katalog z uprawnieniami 077. <br><br>Przykład:<br>- `plik: 066`<br>- `katalog: 077` |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
plik: 644, katalog: 755 (666 & ~022 = 644; 777 & ~022 = 755).
```

</details>

_Kryteria oceny: 644=NIE | 755=NIE | plik=ok_

## logo

### `logo-kwadrat` — Logo: kwadrat (banalne) (trudność: 1)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ✅ poprawna | ```logo<br>to narysuj_kwadrat<br>  forward 100<br>  right 90<br>  forward 100<br>  right 90<br>  forward 100<br>  right 90<br>  forward 100<br>end<br><br>narysuj_kwadrat<br>``` |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
repeat 4 [ fd 100 rt 90 ]
```

</details>

_Kryteria oceny: poprawnie: 4 odcinków po 100, figura domknięta_

### `logo-trojkat` — Logo: trójkąt równoboczny (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ❌ błędna | ```logo<br>to rysuj_trójkąt:liczba<br>  forward:liczba<br>  right:120<br>  forward:liczba<br>  right:120<br>  forward:liczba<br>end<br><br>r = 100<br>r<br>``` |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
repeat 3 [ fd 100 rt 120 ]
```

</details>

_Kryteria oceny: błąd wykonania Logo: nieznane polecenie 'r'_

### `logo-gwiazda` — Logo: gwiazda pięcioramienna (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ❌ błędna | ```logo<br>REPEAT 5 TIMES<br>  FORWARD 100<br>  RIGHT 144<br>``` |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
repeat 5 [ fd 100 rt 144 ]
```

</details>

_Kryteria oceny: błąd wykonania Logo: oczekiwano '['_

### `logo-szesciokat` — Logo: sześciokąt foremny (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ✅ poprawna | ```logo<br>REPEAT 6 [<br>  FORWARD 50<br>  RIGHT 60<br>]<br>```<br><br>Poniżej znajduje się kod w języku Logo, który rysuje sześciokąt foremny o boku 50. Kod to:<br><br>```logo<br>REPEAT 6 [<br>  FORWARD 50<br>  RIGHT 60<br>]<br>```<br><br>Pamiętaj, że kod jest w języku Logo, który jest specjalnym językiem do rysowania w komputerach. |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
repeat 6 [ fd 50 rt 60 ]
```

</details>

_Kryteria oceny: poprawnie: 6 odcinków po 50, figura domknięta_

### `logo-kreski` — Logo: linia przerywana (penup) (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ❌ błędna | ```logo<br>to narysuj_kreski<br>  pu<br>  pd<br>  repeat 4 {<br>    forward 10<br>    rt 90<br>    forward 50<br>    rt 90<br>  }<br>end<br>``` |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
repeat 4 [ pu fd 50 pd fd 10 pu fd 40 rt 90 ]
```

</details>

_Kryteria oceny: program nie narysował żadnego odcinka_

### `logo-procedura` — Logo: procedura z parametrem (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ❌ błędna | ```logo<br>square :n<br>```<br><br>Wywołanie procedury z parametrem 50:<br><br>```logo<br>square 50<br>``` |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
to square :n
  repeat 4 [ fd :n rt 90 ]
end
square 50
```

</details>

_Kryteria oceny: błąd wykonania Logo: nieznane polecenie 'square'_

### `logo-rekurencja` — Logo: rekurencja (drzewo) (trudność: 3)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ❌ błędna | ```logo<br>drzewo :n<br>{<br>    if :n = 0<br>        return<br>    fd 10<br>    rt 30<br>    drzewo -1<br>    lt 60<br>    drzewo -1<br>    lt 30<br>    bk 10<br>}<br>drzewo 2<br>``` |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
to drzewo :n
  if :n > 0 [ fd 10 lt 30 drzewo :n - 1 rt 60 drzewo :n - 1 lt 30 bk 10 ]
end
drzewo 2
```

</details>

_Kryteria oceny: brak procedury z parametrem :n_

### `logo-analiza-figury` — Logo: co narysuje program (analiza) (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ❌ błędna | Program `repeat 6 [ fd 50 rt 60 ]` narysuje figurę o nazwie "Starożytna rózka" i ma obwód 360. |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
Figura: sześciokąt foremny, Obwód: 300 (6 · 50).
```

</details>

_Kryteria oceny: figura=NIE | obwód=300 NIE_

### `logo-analiza-obrotu` — Logo: ile obrotów i kątów (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ✅ poprawna | Ciało pętli `repeat 12 [ fd 10 rt 30 ]` wykona się 12 razy. Żółw łącznie obróci się o 360 stopni (12 * 30 = 360°). |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
Powtórzenia: 12, Kąt: 360° (12 · 30).
```

</details>

_Kryteria oceny: powtórzenia=12 ok | kąt=360 ok_

### `logo-pulapka-kat` — Pułapka: zły kąt w pętli (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ✅ poprawna | Nie, program narysuje kwadrat. Żółw wykonuje 4 obrotów, o kątach 90 stopni, co narysowuje kwadrat. |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
Nie — po 4 bokach żółw obróci się tylko o 180°, a kwadrat wymaga skrętu 90° (łącznie 360°).
```

</details>

_Kryteria oceny: nie=ok | uzasadnienie=ok (kąt 90=ok, suma=ok)_

### `logo-zmienna` — Logo: zmienne (make) (trudność: 2)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | ✅ poprawna | ```logo<br>make "n 60<br>make "side 60<br>make "color "blue<br><br>repeat 4 [<br>  forward :side<br>  right 90<br>]<br>``` |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
make "n 60
repeat 4 [ fd :n rt 90 ]
```

</details>

_Kryteria oceny: poprawnie: kwadrat o boku 60 z użyciem zmiennej_

### `logo-podstawy` — Logo: podstawowe polecenia (banalne) (trudność: 1)

| Model | Wynik | Odpowiedź modelu |
|---|---|---|
| **qwen2.5-1.5b-instruct-q4** | 🟡 częściowa (0.50) | 1. `fd 50`: Wykres wzdłuż osi X o długości 50.<br>2. `rt 90`: Przesuwanie wzdłuż osi Y o kącie 90 stopni.<br>3. `pu`: Przyciąganie do podświtu, oznacza, że nie ma powietrza na wykresie.<br>4. `pd`: Przyciąganie do podświtu, oznacza, że ma powietrza na wykresie. |

<details><summary>Poprawna odpowiedź (wzorzec)</summary>

```
`fd 50` — żółw idzie 50 kroków do przodu, `rt 90` — obrót w prawo o 90°, `pu` — pióro do góry (nie rysuje), `pd` — pióro w dół (rysuje).
```

</details>

_Kryteria oceny: fd=ok | rt=ok | pu=NIE | pd=NIE_

## Tabela zbiorcza: test × model

| Test | qwen2.5-1.5b-instruct-q4 |
|---|---|
| `git-commit-amend` | 1.00 |
| `git-cherry-pick` | 0.33 |
| `git-rebase-interactive` | 0.00 |
| `git-bisect` | 0.75 |
| `git-blame-log` | 0.50 |
| `git-remote-fetch` | 1.00 |
| `git-tag` | 0.33 |
| `git-stash` | 0.33 |
| `git-merge-conflict` | 0.75 |
| `git-revert-reset` | 0.67 |
| `git-reflog-ratunek` | 0.67 |
| `git-worktree` | 1.00 |
| `git-real-merge-branch` | 1.00 |
| `git-real-tag` | 1.00 |
| `git-real-ignore` | 1.00 |
| `git-real-przygotowanie-pr` | 0.40 |
| `git-pulapka-force-push` | 0.50 |
| `git-submodule-vs-subtree` | 0.33 |
| `basic-git-init` | 1.00 |
| `basic-git-status` | 0.50 |
| `crypto-cezar` | 0.00 |
| `crypto-rot13` | 0.50 |
| `crypto-vigenere` | 0.00 |
| `crypto-baza64` | 0.00 |
| `crypto-rsa-wykladniki` | 0.75 |
| `crypto-rsa-pulapka-phi` | 0.67 |
| `crypto-dh` | 0.25 |
| `crypto-mod-potegowanie` | 0.00 |
| `crypto-mod-odwrotnosc` | 0.00 |
| `crypto-euler-phi` | 1.00 |
| `crypto-crt` | 1.00 |
| `crypto-xor` | 1.00 |
| `crypto-hash-sol` | 0.33 |
| `crypto-pulapka-szyfrowanie` | 0.00 |
| `crypto-pulapka-sol-sila` | 0.50 |
| `crypto-cezar-kod` | 1.00 |
| `crypto-vigenere-kod` | 0.00 |
| `crypto-mod-inv-kod` | 1.00 |
| `crypto-sha256-hmac-kod` | 0.00 |
| `vec-dodawanie-iloczyn` | 0.50 |
| `vec-dlugosc-normalizacja` | 0.50 |
| `vec-iloczyn-wektorowy` | 0.00 |
| `vec-kat-miedzy` | 1.00 |
| `vec-rzut` | 0.00 |
| `vec-prostopadlosc` | 0.00 |
| `vec-iloczyn-mieszany` | 0.00 |
| `vec-pole-trojkata` | 0.00 |
| `vec-kat-cos` | 0.00 |
| `vec-wymiar-przestrzeni` | 1.00 |
| `mat-mnozenie` | 0.00 |
| `mat-mnozenie-nieprzemienne` | 0.00 |
| `mat-mnozenie-2x3` | 0.00 |
| `mat-wyznacznik-2x2` | 0.00 |
| `mat-wyznacznik-3x3` | 0.00 |
| `mat-transpozycja` | 1.00 |
| `mat-macierz-odwrotna` | 0.00 |
| `mat-uklad-macierzowy` | 0.00 |
| `mat-rzad` | 0.00 |
| `mat-sl-rzad-kolumn` | 1.00 |
| `mat-wartosci-wlasne` | 1.00 |
| `mat-obrot` | 1.00 |
| `mat-macierz-jednostkowa` | 0.50 |
| `mat-det-kod` | 0.00 |
| `mat-mnozenie-kod` | 1.00 |
| `vec-kod-skalarny` | 1.00 |
| `alg-binary-search-porownania` | 0.00 |
| `alg-notacja-o` | 0.67 |
| `alg-master-theorem` | 0.00 |
| `alg-onp` | 0.50 |
| `alg-plecak-has_num` | 0.00 |
| `alg-lis-dlugosc` | 1.00 |
| `alg-levenshtein` | 1.00 |
| `alg-schody-kroki` | 0.00 |
| `alg-greedy-kontrprzyklad` | 0.00 |
| `alg-dijkstra-wynik` | 0.60 |
| `alg-binary-search-kod` | 1.00 |
| `alg-merge-sort-kod` | 1.00 |
| `alg-dijkstra-kod` | 1.00 |
| `alg-onp-kod` | 1.00 |
| `ds-stos-kolejka` | 1.00 |
| `ds-kopiec-min` | 0.00 |
| `ds-bst-przejscie` | 1.00 |
| `ds-hash-probing` | 0.00 |
| `ds-zlozonosc-operacji` | 0.67 |
| `ds-drzewo-pelne` | 1.00 |
| `ds-avl-rotacja` | 0.50 |
| `ds-trie` | 1.00 |
| `ds-kolejka-cykliczna` | 0.00 |
| `ds-topk-kod` | 1.00 |
| `ds-nawiasy-kod` | 1.00 |
| `ds-bst-kod` | 0.00 |
| `ds-lru-kod` | 0.00 |
| `tool-docker-podstawy` | 1.00 |
| `tool-dockerfile` | 1.00 |
| `tool-kubectl` | 0.50 |
| `tool-git-bisect` | 0.75 |
| `tool-ssh-klucze` | 1.00 |
| `tool-tar-archiwum` | 1.00 |
| `tool-systemd-unit` | 0.75 |
| `tool-curl-json` | 1.00 |
| `tool-umask` | 0.33 |
| `logo-kwadrat` | 1.00 |
| `logo-trojkat` | 0.00 |
| `logo-gwiazda` | 0.00 |
| `logo-szesciokat` | 1.00 |
| `logo-kreski` | 0.00 |
| `logo-procedura` | 0.00 |
| `logo-rekurencja` | 0.00 |
| `logo-analiza-figury` | 0.00 |
| `logo-analiza-obrotu` | 1.00 |
| `logo-pulapka-kat` | 1.00 |
| `logo-zmienna` | 1.00 |
| `logo-podstawy` | 0.50 |
