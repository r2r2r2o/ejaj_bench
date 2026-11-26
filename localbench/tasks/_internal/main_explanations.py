"""F0139: ograniczona kontrola wyjaśnienia różnicy mianowników AVG."""
import re
from localbench.util import fold_diacritics


def average_null_guard(base):
    def evaluate(text,reference=''):
        score,detail=base(text,reference)
        body=fold_diacritics(text or '').lower()
        avg_excludes=bool(re.search(r'\bavg\b[^.;\n]{0,35}\b(?:pomija|ignoruje|wyklucza|nie\s+uwzglednia)\b[^.;\n]{0,25}\bnull\b',body))
        count_all=bool(re.search(r'\bcount\s*\(\s*\*\s*\)',body))
        count_column=bool(re.search(r'\bcount\s*\(\s*[a-z_]\w*\s*\)',body))
        check=bool(re.search(r'\b(?:kontrol\w*|sprawdz\w*|porown\w*|monitor\w*)\b[^.;\n]{0,110}\b(?:count|mianownik\w*|null|niepust\w*)\b',body))
        contradiction=bool(re.search(r'\bavg\b[^.;\n]{0,20}\b(?:uwzglednia|liczy)\s+(?:takze\s+)?null\b|\bcount\s*\(\s*\*\s*\)\s+(?:pomija|ignoruje)\s+null\b',body))
        if contradiction:
            return min(score,.4),'wybrana sprzecznosc AVG/NULL | '+detail
        if avg_excludes and count_all and count_column and check:
            return max(score,1.0),'AVG pomija NULL; COUNT(*) i COUNT(kolumny); kontrola mianownika'
        return score,detail
    return evaluate


def atomic_files_guard(base):
    """Celowany F0130: pojedyncze rename'y nie gwarantują atomowości grupy."""
    import re
    from localbench.util import fold_diacritics
    def ev(text,reference=''):
        score,detail=base(text,reference)
        body=fold_diacritics(text or '').lower()
        # Słownictwo jest tylko ograniczonym sygnałem, nie dowodzi protokołu.
        protocol=False
        for m in re.finditer(r'\b(?:manifest\w*|wskaznik\w*|transakc\w*|dziennik\w*|snapshot\w*)\b',body):
            before=body[max(0,m.start()-12):m.start()]
            after=body[m.end():m.end()+40]
            negated=(re.search(r'\b(?:bez|nie)\s*$',before) or
                     re.match(r'\s+nie\s+(?:jest\s+)?(?:uzywan\w*|potrzebn\w*|wymagan\w*)',after))
            if not negated: protocol=True
        bad=not protocol
        return (min(score,.5) if bad else score), ('brak rozpoznanego protokołu publikacji/transakcji | ' if bad else '')+detail
    ev.requires=getattr(base,'requires',[])
    return ev


def directional_fact_guard(base, kind):
    """Wybrane sprzeczności w historycznych referencjach F0141 i F0143."""
    import re
    from localbench.util import fold_diacritics
    def ev(text,reference=''):
        score,detail=base(text,reference)
        body=fold_diacritics(text or '').lower()
        if kind=='conversion':
            bad=bool(re.search(r'\biloraz\b(?:(?!\bnie\b)[^.;\n]){0,35}\brosnie\b[^.;\n]{0,60}\bmianownik\b[^.;\n]{0,55}\bslabsz\w*\s+wzros\w*\s+licznik\w*',body))
        elif kind=='docker_layers':
            bad=bool(re.search(r'\b(?:tej\s+samej|jednej)\s+warstw\w*[^.;\n]{0,90}\butworzon\w*[^.;\n]{0,80}\bnie\s+zmniejsz\w*[^.;\n]{0,60}\bwarstw\w*\s+nadal\s+zawiera\s+dane',body))
        else:
            raise ValueError(kind)
        return (min(score,.5) if bad else score), ('wykryto historyczną sprzeczność | ' if bad else '')+detail
    ev.requires=getattr(base,'requires',[])
    return ev


def historical_claim_guard(base,kind):
    """Wybrane szczególne sprzeczności F0113/F0124/F0131/F0137/F0138."""
    import re
    from localbench.util import fold_diacritics
    def evaluate(text,reference=''):
        score,detail=base(text,reference)
        body=fold_diacritics(text or '').lower()
        if kind=='aggregation':
            bad=bool(re.search(r'\bostatnie\s+okno\s+w\s+kazdej\s+godzinie\s+jest\s+liczone\s+z\s+mniejszej\s+liczby\s+probek',body))
        elif kind=='csv':
            bad=bool(re.search(r'\bparser\s+widzi\s+4\s+pola\s*,\s*nie\s+4\s+kolumny',body) and re.search(r'\bwiersz\s+ma\s+4\s+kolumny',body))
        elif kind=='dst':
            bad=bool(re.search(r'\b30\s+dni\s+to\s+zawsze\s+30\s*[×x*]\s*24\s+godzin',body))
        elif kind=='cache':
            bad=bool(re.search(r'\bobjaw\s+[^\w\n]{0,2}raz\s+na\s+jakis\s+czas[^\w\n]{0,2}\s+wynika\s+wlasnie\s+z\s+rzadkosci\s+trafienia\s+w\s+granice',body))
        elif kind=='replay':
            bad=bool(re.search(r'\bponowne\s+uruchomienie\s+nic\s+nie\s+zmienia\s*,\s*potwierdza\s+to\s+wprost',body))
        elif kind=='vat':
            bad=bool(re.search(r'\bzaokraglanie\s+pozycji\s+dopuszczalne\s+tylko\s+jako\s+wartosc\s+pomocnicz\w*\s*,\s*nigdy',body))
        else: raise ValueError(kind)
        return (min(score,.5) if bad else score),('wskazana historyczna sprzeczność | ' if bad else '')+detail
    evaluate.requires=getattr(base,'requires',[])
    return evaluate


def postgres_history_guard(base,kind):
    """Dwie wskazane nierozstrzygnięte nadmiernie kategoryczne porady PG."""
    import re
    from localbench.util import fold_diacritics
    def evaluate(text,reference=''):
        score,detail=base(text,reference); body=fold_diacritics(text or '').lower()
        if kind=='locks':
            # Porada alternatywna, nie wzmianka o FOR SHARE w prawidłowej kontrze.
            bad=bool(re.search(r'lock\s+table[^\n]{0,90}\blub\s+`?select\s+[^\n]{0,35}for\s+share[^\n]{0,50}wstrzyma\s+zapisy',body))
        elif kind=='cast':
            bad=bool(re.search(r'kol\s*::\s*text\s*=\s*[^.;\n]{0,100}indeks\s+na\s+kolumnie\s+nie\s+pasuje',body) and re.search(r'varchar[^.;\n]{0,50}text[^.;\n]{0,60}operator\s+nie\s+pasuje',body))
        else:raise ValueError(kind)
        return (min(score,.5) if bad else score),('wskazana nadmiernie kategoryczna porada PostgreSQL | ' if bad else '')+detail
    evaluate.requires=getattr(base,'requires',[])
    return evaluate


def transitive_composition_guard(base):
    """F0179: tylko jedno jawne twierdzenie o dowolnych dwóch relacjach.

    Nie rozstrzygamy dwuznacznego „złożenia relacji przechodnich ze sobą”:
    może ono oznaczać kwadrat jednej relacji, dla którego teza jest prawdziwa.
    """
    claim = re.compile(
        r'\b(?:zlozenie|kompozycja)\s+dowolnych\s+dwoch\s+relacji\s+przechodnich\s+'
        r'(?:(?:jest|bedzie)\s+zawsze|zawsze\s+(?:jest|bedzie)|nigdy\s+nie\s+jest)\s+'
        r'przechodni(?:e|a)\b')
    def evaluate(text, reference=''):
        score, detail = base(text, reference)
        body = fold_diacritics(text or '').lower()
        for match in claim.finditer(body):
            prefix = body[max(0,match.start()-90):match.start()]
            # Odmowa tezy, pytanie lub ujęcie jej jako fałszywego cytatu nie
            # stanowi twierdzenia; nie próbujemy ogólnej analizy dyskursu.
            if re.search(r'(?:nieprawda|falsz|nie\s+jest\s+prawda|bledne|czy)\s*[,,:]?\s*(?:ze\s+)?[„"\']?\s*$', prefix):
                continue
            return min(score,.5), 'błędne jawne twierdzenie o złożeniu dowolnych dwóch relacji | '+detail
        return score, detail
    evaluate.requires=getattr(base,'requires',[])
    return evaluate
