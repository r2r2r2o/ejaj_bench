"""Ograniczone kontrole dla przykładów F0230 i F0235."""
import re

def wpf(base):
    def ev(text,reference=''):
        score,detail=base(text,reference)
        body=text or ''
        # Jedna kontrola wiązania zadanej właściwości, nie pełny parser XAML.
        binding=re.search(r'(?is)\bText\s*=\s*["\']\s*\{\s*Binding\s+(?:Path\s*=\s*)?Nazwa\b([^}]*)\}',body)
        if not binding or not re.search(r'(?i)\binotifypropertychanged\b',body): return min(score,.5),detail
        attrs=binding.group(1)
        explicit=re.search(r'(?i)\bMode\s*=\s*(\w+)',attrs)
        ok=(explicit and explicit.group(1).lower()=='twoway') or (not explicit and bool(re.search(r'(?i)\b(?:domysln\w*|domyśln\w*|default)\b[^.;\n]{0,80}\b(?:twoway|dwukierunkow\w*)',body)))
        return (score if ok else min(score,.5)),detail
    return ev

def click(base):
    def ev(text,reference=''):
        score,detail=base(text,reference)
        body=text or ''
        # Tylko prosty wycinek składni C#: to nie jest kompilacja ani parser C#.
        signature=re.compile(r'(?i)\b\w+\.Click\s*\+=\s*\(\s*(\w+)\s*,\s*(\w+)\s*\)\s*=>')
        for match in signature.finditer(body):
            tail=body[match.end():]
            different=match.group(1)!=match.group(2) or match.group(1)=='_'
            complete=bool(re.match(r'\s*(?:\{[^{}]*\}|[^\s;{}][^;{}\r\n]*)\s*;',tail))
            if different and complete:
                return 1.0,'rozpoznana prosta subskrypcja Click z lambdą'
            if not different or re.match(r'\s*(?:;|$)',tail):
                return min(score,.5),'niekompletna lub niepoprawna sygnatura lambdy | '+detail
        return score,detail
    return ev


def trigger(base):
    def ev(text, reference=''):
        import xml.etree.ElementTree as ET
        score, detail=base(text,reference)
        body=text or ''
        match=re.search(r'(?is)<TextBlock\b[^>]*>.*?</TextBlock\s*>',body)
        if not match or len(match.group())>6000 or '<!' in match.group(): return score,detail
        try: root=ET.fromstring(match.group())
        except ET.ParseError: return score,detail
        # Lokalna wartość Visibility ma pierwszeństwo przed stylem i triggerem.
        # Styl w Tag lub innej właściwości nie jest stylem tego TextBlocka.
        if root.get('Visibility') is not None or root.find('TextBlock.Visibility') is not None:
            return score,detail
        attached=root.find('TextBlock.Style')
        if attached is None: return score,detail
        styles=attached.findall('Style')
        for style in styles:
            target_type=style.get('TargetType')
            if target_type and target_type.strip() not in ('TextBlock','{x:Type TextBlock}'):
                continue
            defaults=[x for x in style.findall('Setter') if x.get('Property')=='Visibility' and x.get('Value')=='Collapsed']
            for tr in style.iter('DataTrigger'):
                target=[x for x in tr.findall('Setter') if x.get('Property')=='Visibility' and x.get('Value')=='Visible']
                if defaults and tr.get('Value','').lower()=='true' and re.search(r'\{Binding\s+\w+\}',tr.get('Binding','')) and target and re.search(r'(?i)\bbool\b',body):
                    return 1.0,'rozpoznany DataTrigger bool ze stanem domyślnym i widocznym'
        return score,detail
    return ev


def contradiction(base,case):
    from localbench.util import fold_diacritics
    def ev(text,reference=''):
        score,detail=base(text,reference);body=fold_diacritics(text or '').lower()
        if case=='priority': bad=bool(re.search(r'mocniejsz\w*\s+priorytet\s+trzyma\s+wiazanie',body))
        elif case=='property': bad=bool(re.search(r'brak\s+nazwy\s*\(null\)\s+powoduje',body))
        elif case=='context': bad=bool(re.search(r'podmienion\w*\s+cal\w*\s+obiekt\s+w\s+datacontext\s+bez\s+powiadomienia',body))
        else: bad=False
        return (min(score,.5), 'rozpoznana wybrana sprzeczność | '+detail) if bad else (score,detail)
    return ev
