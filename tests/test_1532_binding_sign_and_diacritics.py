"""test_1532_binding_sign_and_diacritics — wyodrębnione z tests/test_shard08_polish_units.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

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
 assert _evaluate(get_task(key),wrong)[0] < 1

