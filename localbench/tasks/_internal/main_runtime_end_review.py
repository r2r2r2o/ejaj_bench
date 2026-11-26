"""Wąskie statyczne kontrole historycznych błędów, nie uruchomienie usług."""
import re
from localbench.util import fold_diacritics

def guard(base,kind):
    def evaluate(text,reference=''):
        score,detail=base(text,reference)
        body=fold_diacritics(text or '').lower()
        bad=False
        # Gałąź 'azure' usunięta 2026-11-24: wzorzec (`az login` + Entra bez
        # `--auth-mode login` = sprzeczność) ścinał odpowiedź, która wg testu
        # `test_polecenie_azure_musi_miec_realne_flagi` i bazy `_azure_upload_eval`
        # jest poprawna („po `az login` (Entra ID)” to akceptowane poświadczenie).
        if kind=='managed_disk':
            bad=bool(re.search(r'\bdysk\s+zarzadzany\s+z\s+replikacja\s+geograficzna',body) and not re.search(r'\bdysk\w*\s+zarzadzan\w*[^.;\n]{0,60}\bnie\s+ma\w*[^.;\n]{0,30}\bgrs',body))
        elif kind=='coins':
            bad=bool(re.search(r'\bproba\s+20\s+rzutow\s+jest\s+za\s+mala\s*,\s*by\s+wykryc\s+tendencje',body))
        elif kind=='ps_files':
            bad=bool(re.search(r'\bget-childitem\s*\|\s*sort-object\s+length',body))
        elif kind=='ps_error':
            bad=bool(re.search(r'zatrzyman\w*\s+wymusz\w*[^.;\n]{0,130}(?:\balbo|/)\s+blok\s+`?try\s*\{',body))
        elif kind=='ps_interpolation':
            bad=bool(re.search(r'\bdwukropek\s*,\s*wlasciwosc\)[^.;\n]{0,100}\bnawias\w*\s+klamrow\w*',body))
        elif kind=='ps_exit':
            bad=bool(re.search(r'\bsam\s+wyjatek\s+nie\s+oznacza\s+niepowodzenia\s+dla\s+wywolujac\w*',body))
        elif kind=='ps_scalar':
            bad=bool(re.search(r'\$x\s*\[0\]\s+juz\s+sie\s+nie\s+uda',body) or re.search(r'\$x\.foreach\([^)]*\)\s+juz\s+nie',body))
        elif kind=='yaml_merge':
            bad=bool(re.search(r'\bprzy\s+dwoch\s+`?<<`?\s+wygrywa\s+pierwszy',body))
        elif kind=='yaml_scope':
            bad=bool(re.search(r'\bjednego\s+strumienia\s+yaml\s*\(ten\s+sam\s+dokument\s*=\s*ten\s+sam\s+plik',body))
        elif kind=='yaml_load':
            bad=bool(re.search(r'\bdomysln\w*\s+`?yaml\.load`?\s*\(bez\s+loadera\)\s+potrafi',body))
        elif kind=='yaml_tabs':
            bad=bool(re.search(r'\bzamien\s+wszystkie\s+tabulator\w*',body))
        elif kind=='haxm':
            bad=bool(re.search(r'\bhaxm\s*/\s*hyper-v\s+na\s+windows',body) and not re.search(r'\b(?:historyczn\w*|nie\s+uzywa|przestarzal\w*)\b',body))
        elif kind=='signing':
            bad=bool(re.search(r'\butrat\w*\s+blokuj\w*\s+aktualizac\w*\s+w\s+sklepie\s+na\s+zawsze',body))
        else: raise ValueError(kind)
        return (min(score,.5) if bad else score),('wskazana historyczna sprzeczność | ' if bad else '')+detail
    evaluate.requires=getattr(base,'requires',[])
    return evaluate
