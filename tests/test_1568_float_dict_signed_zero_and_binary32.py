"""test_1568_float_dict_signed_zero_and_binary32 — wyodrębnione z tests/test_shard08_reference_semantics.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import struct

def test_float_dict_signed_zero_and_binary32():
 assert 0.0==-0.0 and hash(0.0)==hash(-0.0) and {0.0:'v'}[-0.0]=='v'
 assert 0.1+0.2!=0.3
 f=lambda x:struct.unpack('f',struct.pack('f',x))[0]
 assert f(f(.1)+f(.2))==f(.3)

