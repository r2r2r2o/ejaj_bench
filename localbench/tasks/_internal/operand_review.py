"""Wybrane związania operandów F0214; nie emuluje powłoki."""
import re


def umask(base):
    def evaluate(text, reference=''):
        score, detail = base(text, reference)
        body=(text or '').lower()
        # Rozpoznaj wymagany format; liczby w wyjaśnieniu są niezależne.
        match=re.search(r'\bplik\s*:\s*0?(\d{3})\s*[,;]\s*katalog\s*:\s*0?(\d{3})\b',body)
        if not match or match.groups()!=('644','755'):
            return min(score,.0),'brak wymaganego przypisania plik 644, katalog 755 | '+detail
        return score,detail
    return evaluate


def bisect(base):
    def evaluate(text, reference=''):
        score,detail=base(text,reference)
        # Komentarze nie są poleceniami. Nie interpretujemy zmiennych,
        # podstawień powłoki ani wszystkich kombinacji opcji bisect start.
        lines=[line.split('#',1)[0].strip() for line in (text or '').splitlines()]
        commands='\n'.join(lines)
        wrong=bool(re.search(r'\bgit\s+bisect\s+(?:bad\s+v1\.0|good\s+HEAD)(?=\s|$)',commands,re.I))
        if wrong:
            return min(score,.0),'bledne przypisanie good/bad do v1.0/HEAD | '+detail
        return score,detail
    return evaluate
