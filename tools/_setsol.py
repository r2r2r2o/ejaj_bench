"""Podmiana `solution` przez literal repr() — odporna na wielolinijkowe napisy."""
import ast

BS = chr(92)


def znajdz_koniec(s, start):
    i, gleb = start, 0
    while i < len(s):
        ch = s[i]
        if ch in '"\'':
            q = ch
            if s[i:i + 3] == q * 3:
                i = s.find(q * 3, i + 3) + 3
                continue
            i += 1
            while i < len(s):
                if s[i] == BS:
                    i += 2
                    continue
                if s[i] == q:
                    i += 1
                    break
                i += 1
            continue
        if ch in '([{':
            gleb += 1
        elif ch in ')]}':
            if gleb == 0:
                return i
            gleb -= 1
        elif ch == ',' and gleb == 0:
            return i
        i += 1
    return len(s)


def ustaw(path, klucz, nowa):
    s = open(path, encoding='utf-8').read()
    i = s.index(f'key="{klucz}"')
    j = s.index('solution=', i)
    start = j + len('solution=')
    koniec = znajdz_koniec(s, start)
    s = s[:j] + 'solution=' + repr(nowa) + s[koniec:]
    ast.parse(s)
    open(path, 'w', encoding='utf-8').write(s)
    print('ok', klucz)


if __name__ == '__main__':
    P = 'localbench/tasks/etap28_8.py'

    ustaw(P, 'wiedza-h-daty-porzadek',
          'Kolejność: wynalezienie DRUKU (Gutenberg, ok. 1440–1455, XV wiek), upadek '
          'KONSTANTYNOPOLA (1453, XV wiek), odkrycie AMERYKI (1492, XV wiek), REWOLUCJA '
          'FRANCUSKA (1789, XVIII wiek). Najwcześniej druk, więc druku i upadku Konstantynopola '
          'nie należy mylić. Najmniej czasu dzieli upadek Konstantynopola (1453) i odkrycie '
          'Ameryki (1492) — to zaledwie kilkadziesiąt lat w obrębie tego samego XV wieku.')

    ustaw(P, 'wiedza-v-wielkie-liczby',
          'W skali długiej (polskiej) bilion ma 12 zer (10^12), a miliard to tysiąc milionów '
          '(10^9). W skali krótkiej (amerykańskiej) „billion” ma 9 zer — czyli to, co po polsku '
          'nazywamy miliardem. Stąd pomyłki w tłumaczeniach i w danych: amerykański „1 billion” '
          'to polski miliard, a nie bilion. Różnica jest systematyczna powyżej miliona.')

    ustaw(P, 'pl-h-tryb-warunkowy',
          'Forma „bym zrobiła” vs „bym zrobił” różni się RODZAJEM (żeński vs męski) — cząstka '
          '`-bym` sama nie niesie rodzaju, robi to imiesłów. Zapis: po CZASOWNIKU cząstkę pisze '
          'się ŁĄCZNIE („zrobiłbym”), a gdy stoi PRZED czasownikiem — OSOBNO („bym zrobił”). '
          'Cząstka odmienia się przez OSOBY (bym, byś, by, byśmy, byście), czyli jest ruchomą '
          'końcówką osobową, a nie formą rodzajową.')

    ustaw(P, 'pl-u-interpunkcja-przecinek',
          'Przed „że” przecinek stawiamy ZAWSZE, gdy wprowadza ZDANIE PODRZĘDNE („Wiem, że '
          'przyjdziesz”) — jest to obowiązkowe. Przed „lub”/„albo”/„czy” przecinka zwykle NIE '
          'STAWIAMY, gdy łączy człony WSPÓŁRZĘDNE łączne („kawa lub herbata”). WYJĄTEK: '
          'przecinek przed „lub” pojawia się, gdy spójnik się powtarza, a przed „że” wtedy, gdy '
          '„że” nie wprowadza zdania podrzędnego. Dodatkowa trudność: „jednak” i „chyba że” '
          'zachowują się inaczej niż proste spójniki.')
