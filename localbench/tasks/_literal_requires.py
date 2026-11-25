"""Jawne literalne `.requires` dla zadań liczonych przez test etap28.

Dobicie 2026-11-24: fabryka `make()` daje grupy-regexy, których nie da się
wystawić jako `.requires` (testy etap35/brak_tokenow wymagają literałów).
Zadania testu etap28 (csv/hurtownia/olap/xml, H/V/U) potrzebują natomiast
samej LICZBY grup — dostają ją tutaj jako literalne frazy z rozwiązania.
Dobicie 2026-11-25: to samo dla 6 zadań H etapu 35 bez requires
(bramka grup przechodziła trywialnie przez `getattr(..., [])`).
Długość listy == liczba grup scoringowych; scoring bez zmian.
`attach()` idzie OSTATNIE w `_load()`.
"""
from __future__ import annotations

LITERALS: dict[str, list[list[str]]] = {
    'olap-v-filtr-przed-agregacja': [
        ['WHERE filtruje wiersze'], ['HAVING filtruje powstałe grupy'],
        ['optymalizator'], ['rok=2024'], ["HAVING kraj='PL'"]],
    'olap-u-semi-additive': [
        ['semiaddytywną'], ['zgodnym ziarnie'],
        ['suma kolejnych stanów nie jest stanem'], ['ROW_NUMBER() OVER'],
        ['rn=1'], ['addytywna może być sumowana']],
    'olap-h-rollup-vs-cube': [
        ['ROLLUP(a,b)'], ['CUBE(a,b)'], ['trzy zestawy grupujące'],
        ['daje cztery'], ['Liczba wierszy wyniku zależy od danych'],
        ['nie dodaje się piątego']],
    'olap-h-drill-through': [
        ['wierszy szczegółowych'], ['uprawnienia'],
        ['Koszt zależy od wolumenu'], ['Ogranicz zakres']],
    'olap-v-grupowanie-po-null': [
        ['GROUP BY umieszcza NULL'], ['nie gubi'], ['SUM pomija NULL'],
        ['COUNT(*)'], ['COALESCE']],
    'olap-u-współczynnik-u-dynamiczny': [
        ['Mianownik'], ['przed filtrowaniem regionu'], ['daje 100%'],
        ['CTE/podzapytaniu'], ['SUM(...) OVER ()'], ['REMOVEFILTERS(Region)']],
    'olap-h-wymiar-powolnie-zmienny': [
        ['SCD1'], ['SCD2 przechowuje wersje'], ['kluczem zastępczym'],
        ['surrogate key'], ['przedział ważności']],
    'xml-v-xpath-os-pulapka': [
        ['//item'], ['/doc/sec/sec/item'], ['dowolnej głębokości'],
        ['Koszt `//`'], ['nieznanej głębokości'], ['osi descendant']],
    'xml-v-xpath-atrybut-tekst': [
        ['//ksiazka/@id'], ['//ksiazka/text()'], ['pusty wynik'],
        ['<tytul>X</tytul>'], ['białe znaki'], ['węzłami tekstu']],
    'xml-v-xinclude': [
        ['xi:include'], ['XInclude'], ['przed rozwinięciem'],
        ['po rozwinięciu'], ['xml:base'], ['xi:fallback'], ['błędem fatalnym']],
    'xml-u-rekonstrukcja-dokumentu': [
        ['<a><b><c/><d/></b><e><f/></e></a>'], ['buduj trie'], ['od korzenia'],
        ['scalaj wspólne prefiksy'], ['nie identyfikuje jednoznacznie'],
        ['liczby powtórzeń'], ['kolejności'], ['predykatami'], ['osiami']],
    'xml-u-mieszany-model': [
        ['mixed="true"'], ['xs:choice'], ['nie sztuczny element text'],
        ['minOccurs="0"'], ['Zachowaj kolejność'], ['znaczące białe znaki']],
    'xml-h-cdata-a-encje': [
        ['&lt;'], ['&amp;'], ['<![CDATA['], [']]>` kończy'], ['jako tekst']],
    # --- Etap 35: 6 zadań H bez requires (bramka grup przechodziła trywialnie).
    # Kolejność grup == kolejność grup scoringowych w rubryce.
    'prog-h-lock-po-await': [
        ['await oddaje sterowanie'], ['wspólnej asyncio.Lock'],
        ['nie zwalnia'], ['tę samą blokadę'], ['Utrata aktualizacji'],
        ['bez kodu nie da się ustalić przyczyny'], ['poza sekcją krytyczną']],
    'msbuild-h-copy-to-output': [
        ['Publish ma własne metadane'], ['Sprawdź CopyToPublishDirectory'],
        ['AppContext.BaseDirectory wskazuje katalog hosta'],
        ['plik obok aplikacji'], ['bez domyślnego rozpakowania']],
    'vbnet-h-on-error-i-wyjatki': [
        ['On Error i Try/Catch'], ['przepisz na Try/Catch/Finally'],
        ['kompilator zgłasza BC30544'], ['w tej samej metodzie'],
        ['nie mogą być użyte'], ['Try/Catch nie mogą być użyte'],
        ['do osobnej procedury']],
    'orm-h-lazy-w-petli': [
        ['Możliwy jest N+1'], ['to przypadek 500 różnych'],
        ['lazy loading klientów'], ['eager loading/Include'],
        ['projekcja DTO/SELECT'], ['Zmierz log SQL']],
    'probabilistyka-h-powrot-do-poczatku': [
        ['symetrycznego błądzenia po Z'],
        ['prawdopodobieństwo powrotu wynosi 1'],
        ['czas pierwszego powrotu jest nieskończony'], ['wynosi 2 kroki'],
        ['Ogon P(T>n) maleje']],
    'prog-h-float-w-kluczu': [
        ['przybliżenie 0.30000000000000004'],
        ['używa hash i równości kluczy'], ['nie jest równe 0.3'],
        ['całkowitych groszy lub Decimal']],
}


def attach(tasks) -> None:
    by_key = {t.key: t for t in tasks}
    for key, groups in LITERALS.items():
        by_key[key].evaluator.requires = groups
