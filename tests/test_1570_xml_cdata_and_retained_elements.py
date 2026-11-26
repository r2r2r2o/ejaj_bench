"""test_1570_xml_cdata_and_retained_elements — wyodrębnione z tests/test_shard08_reference_semantics.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import xml.etree.ElementTree as ET
import pytest

def test_xml_cdata_and_retained_elements():
 x=ET.fromstring('<x><![CDATA[a < b & c]]></x>');assert x.text=='a < b & c'
 with pytest.raises(ET.ParseError):ET.fromstring('<x><![CDATA[a < b & c]]</x>')
 root=ET.fromstring('<root>'+''.join('<r>1</r>' for _ in range(1000))+'</root>')
 for node in list(root):node.clear()
 assert len(root)==1000
 for node in list(root):root.remove(node)
 assert len(root)==0

