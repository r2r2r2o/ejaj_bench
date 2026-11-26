"""Wąskie strażniki wybranych kontrprzykładów F0272–F0286.

Nie rozumieją ogólnie negacji, roli aktorów, ani semantyki C#/SOAP/ML.
"""
import re
from localbench.util import fold_diacritics

REFERENCES={
'ml-u-niezbalansowane-klasy': 'Model zawsze NIE ma 99% dokładności, ale 99% badanego modelu samo nie przesądza, czy jest bezużyteczny ani czy jest lepszy. Potrzebna macierz pomyłek, precyzja, czułość recall, krzywa PR i koszty błędów, w tym fałszywych alarmów. Na 10000 transakcji z 100 oszustwami TP=100, FP=100, FN=0, TN=9800 daje 99% dokładności, recall 100% i precyzję 50%. Znaczenie zależy od kosztów i kontekstu.',
'soap-pulapka-document-literal': 'Styl WSDL document opisuje dokument, rpc modeluje operację i parametry. Literal i encoded to osobna oś użycia. document/literal korzysta ze schematu XSD; rpc/literal też może spełniać WS-I Basic Profile. encoded nie spełnia ograniczenia WS-I. Nie należy utożsamiać samego RPC z encoded.',
'ml-v-selekcja-cech': 'Nadmierne dopasowanie szumu sprawia, że trening rośnie, a walidacja spada. Współliniowość utrudnia interpretację. Selekcja i regularyzacja powinny odbywać się w treningu, w zagnieżdżonej walidacji krzyżowej albo na walidacji, bez dostępu do końcowego zbioru testowego; na nieużywanym do wyboru teście oceniamy końcowy model.',
'soap-u-utrzymanie-kontraktu': 'Zgodność wstecz: dodawanie opcjonalnych elementów bywa bezpieczne, jeśli klient toleruje rozszerzenia; ścisła walidacja starego XSD może je odrzucić. Usuwanie lub zmiany znaczenia pól mogą łamać kontrakt. Wersjonowanie, równoległe wersje, przestrzeń nazw, telemetria użycia, harmonogram i okres przejściowy ograniczają ryzyko. Trudna jest koordynacja zespołów oraz długo utrzymywany klient, którego nie da się zmienić.',
'soap-v-wsdl-niezgodny': 'Porównaj kontrakt i wersję WSDL, schemat XSD, namespace, typy i kolejność elementów oraz walidację serwera. Regeneracja klienta może pomóc przy niezgodności wygenerowanych typów i operacji. Zmiana samej dokumentacji WSDL nie wymaga regeneracji; zmiana adresu może wymagać konfiguracji.',
'webforms-h-viewstate-wielokrotnosc': 'Przy postback LoadViewState i LoadPostData odtwarzają stan i dane przed Page_Load. Bezwarunkowe przypisanie w Page_Load nadpisuje wartość użytkownika przed zdarzeniem. Inicjalizuj tylko przy pierwszym wejściu if (!IsPostBack), jeśli to odpowiada wymaganiom. Dane istniejących kontrolek można czytać w Page_Load; SaveState następuje później, więc nowa wartość może zostać zapisana do ViewState.'
}

def wrap(base,kind):
    def ev(text,reference=''):
        score,detail=base(text,reference)
        body=fold_diacritics(text or '').lower()
        bad=False
        if kind=='fraud':
            bad=bool(re.search(r'\b(?:model\s+jest\s+bezuzyteczn\w*|99\s*%[^.;\n]{0,35}oznacza\s+zawsze\s+nie)',body))
        elif kind=='soap_basic':
            bad=not bool(re.search(r'\brest\b[^.;\n]{0,90}\b(?:styl\w*|architektur\w*|zasob\w*|bez\s+koperty)\b',body) or re.search(r'\b(?:styl\w*|architektur\w*)[^.;\n]{0,50}\brest\b',body))
        elif kind=='soap_style':
            # Dobicie 2026-11-24: sama bliskość rpc/encoded + WS-I łapała też
            # pytanie („wskaz rolę XSD i WS-I”) — wymagany czasownik twierdzący.
            bad=bool(re.search(r'rpc\s*/\s*encoded[^.;\n]{0,80}?(?:jest|zosta[łl]\w*|bywa|uchodzi|uwazan\w*|uznan\w*|zalecan\w*|gwarantuje|zapewnia|spelnia)[^.;\n]{0,40}(?:ws-i|interoperac)',body) or re.search(r'document\s*/\s*literal[^.;\n]{0,65}koduje\s+wywolanie',body))
        elif kind=='signature':
            bad=bool(re.search(r'podpisuj\w*[^.;\n]{0,30}klucz\w*\s+publiczn\w*',body) or re.search(r'weryfikuj\w*[^.;\n]{0,30}klucz\w*\s+prywatn\w*',body))
        elif kind=='lifecycle':
            terms=['preinit','init','preload','load','prerender','render','unload']
            positions=[m.start() if (m:=re.search(r'\b'+s+r'\b',body)) else -1 for s in terms]
            bad=all(p>=0 for p in positions) and positions!=sorted(positions)
            bad |= bool(re.search(r'(?:po|dopiero\s+po)\s+unload',body))
        elif kind=='postback':
            bad=bool(re.search(r'if\s*\(\s*ispostback\s*\)',body) and not re.search(r'if\s*\(\s*!\s*ispostback\s*\)',body))
        elif kind=='token':
            bad=bool(re.search(r'(?:kazd\w*|przy\s+kazd\w*)[^.;\n]{0,25}postback\w*[^.;\n]{0,35}now\w*[^.;\n]{0,20}token',body) and re.search(r'bez\s+porown\w*',body))
        elif kind=='features':
            bad=bool(re.search(r'(?:dobieraj|wybieraj|wybierz)[^\n]{0,100}(?:zbior\w*\s+testow\w*|test\w*)[^\n]{0,180}(?:tym\s+samym\s+tescie|ten\s+sam\s+test)',body))
        elif kind=='contract':
            bad=bool(re.search(r'(?:gwarant\w*|zawsze\s+bezpiecz\w*)[^.;\n]{0,120}(?:scisl\w*|starego\s+xsd)',body))
        elif kind=='wsdl':
            bad=bool(re.search(r'(?:kazd\w*\s+zmian\w*\s+wsdl|kazdej\s+zmianie\s+wsdl)[^.;\n]{0,100}(?:wylacznie|dokumentac|documentation)',body))
        elif kind=='viewstate':
            bad=bool(re.search(r'(?:zmian\w*|wartosc)[^.;\n]{0,90}(?:odtwarzan\w*|wrac\w*|zastapion\w*)[^.;\n]{0,35}(?:stara|viewstate)',body))
        else: raise ValueError(kind)
        return (min(score,.5) if bad else score), ('wybrana sprzeczność lub brak F0272-F0286 | ' if bad else '')+detail
    ev.requires=getattr(base,'requires',[])
    return ev
