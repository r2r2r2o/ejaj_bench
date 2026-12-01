"""Regresje oceny odpowiedzi o Kubernetes."""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_k8s_review(old_review_answers):
    keys = ('k8s-pulapka-brak-limits', 'k8s-v-pamiec-limit', 'k8s-v-siec-miedzy-uslugami',
            'k8s-h-aktualizacja-przerwala')
    for key in keys:
        t=get_task(key)
        assert t is not None and t.solution is not None, key
        assert _evaluate(t,t.solution)[0]==1,(key,_evaluate(t,t.solution))
        assert _evaluate(t,t.prompt)[0]<.5,key
        assert _evaluate(t,old_review_answers[key])[0]<2/3,(key,_evaluate(t,old_review_answers[key]))
    t=get_task('k8s-v-pamiec-limit')
    assert t is not None
    good='Sprawdź ostatni stan, reason OOMKilled i kod 137: limit pamięci kontenera egzekwowany przez cgroup może zabić proces przez SIGKILL. Request to żądanie rezerwacji do planowania, nie drugi sufit zużycia; przekroczenie request samo w sobie nie zabija procesu. Przy MemoryPressure kubelet może wyeksmitować Pod według priorytetu i zużycia względem requests. Scheduler dobiera węzeł dla nowego Poda, nie usuwa działających za przekroczenie request. Profiluj szczyt.'
    assert _evaluate(t,good)[0]==1
    t=get_task('k8s-h-aktualizacja-przerwala')
    assert t is not None
    good='RollingUpdate czeka na gotowość nowych Podów. Jeśli readiness probe nie przechodzi, rollout zatrzyma się w granicach strategii. Zbierz opis, logi i zdarzenia, sprawdź historię, wykonaj rollback do poprzedniej rewizji. Jedna replika nie wymusza przerwy: maxUnavailable: 0 i maxSurge: 1 pozwalają utrzymać stary zdrowy Pod aż nowy będzie gotowy, o ile węzły mają zapas zasobów.'
    assert _evaluate(t,good)[0]==1

