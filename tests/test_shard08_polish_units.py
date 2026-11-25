import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench.scoring import effective_score

@pytest.mark.parametrize('key,wrong',[
 ('pl-gramatyka-przypadki','M: kota, D: kot, C: kotu, B: kota, N: kotem, Ms: kocie, W: kocie'),
 ('pl-czesci-mowy','szybki: przysłówek, wczoraj: przymiotnik, dwa: liczebnik'),
 ('pl-antonimy','gorący - lekki\nciężki - zimny\nwcześnie - zamykać\notwierać - późno'),
 ('pl-poprawnosc','Wczoraj poszedłem do sklepu i kupiłem piec jabłek.'),
 ('pl-poprawnosc','Wczoraj poszedłem do szkoły i kupiłem pięć jabłek.'),
 ('pl-skladnia','Podmiot: podarowała, Orzeczenie: dziewczynka, Dopełnienia: koleżance, książkę.'),
 ('pl-ortografia','koń, hałas, mąż, żółw, wieża'),
 ('pl-ortografia','kon, maz, halas, zolw, wieza'),
 ('basic-html','<head> widoczny nagłówek strony. <header> zawiera metadane.'),
 ('wiedza-h-przeliczniki','735,5 W, 1024 B binarnie, +273,15 °C'),
])
def test_binding_sign_and_diacritics(key,wrong):
 assert effective_score(_evaluate(get_task(key),wrong)[0])<1

@pytest.mark.parametrize('key',[
 'pl-gramatyka-przypadki','pl-czesci-mowy','pl-antonimy','pl-poprawnosc','pl-skladnia',
 'pl-ortografia','pl-homonimy','wiedza-h-przeliczniki','wiedza-nauka','basic-html',
 'clean-naming','wiedza-informatyka'])
def test_references(key):
 t=get_task(key);assert _evaluate(t,t.solution)[0]==1


def test_distinct_lock_senses():
 assert _evaluate(get_task('pl-homonimy'),'zamek drzwi otwierany kluczem\nzamek w kurtce suwak\nzamek warowna budowla')[0]==1
 assert _evaluate(get_task('pl-homonimy'),'zamek w kurtce, suwak w spodniach, błyskawiczny zamek odzieży')[0]<1
