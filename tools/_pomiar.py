"""Pomiar partii: solution == 1.00, prompt < 0.5, bełkot < 0.5, liczba grup."""
import sys
sys.path.insert(0, '.')
from localbench.tasks import get_tasks, level_letter
from localbench.quality import _evaluate

DOM = tuple(sys.argv[1].split(',')) if len(sys.argv) > 1 else ('aws', 'docker', 'yaml', 'terraform')
BELKOT = "asdf qwer zxcv nie wiem chyba tak lorem ipsum dolor 1234"
problem = []
grupy = {}
for d in DOM:
    for t in get_tasks(domains=[d]):
        L = level_letter(t.level)
        req = getattr(t.evaluator, "requires", None)
        if req:
            grupy.setdefault(L, []).append(len(req))
        if not t.solution:
            continue
        for nazwa, txt, min_score in (("solution", t.solution, 1.0), ("prompt", t.prompt, 0.5),
                                      ("belkot", BELKOT, 0.5), ("niewiem", "Nie wiem.", 0.5)):
            try:
                sc, det = _evaluate(t, txt)
            except Exception as e:
                problem.append((t.key, nazwa + ' WYJATEK', str(e)[:60]))
                continue
            if nazwa == "solution" and sc < min_score:
                problem.append((t.key, nazwa, round(sc, 2), det[:90].replace('\n', ' ')))
            elif nazwa != "solution" and sc >= min_score:
                problem.append((t.key, nazwa, round(sc, 2), det[:90].replace('\n', ' ')))

print('LICZBA GRUP (sr):', {k: round(sum(v) / len(v), 2) for k, v in sorted(grupy.items())})
print('PROBLEMY:', len(problem))
for p in problem:
    print(' -', ' | '.join(str(x) for x in p))
