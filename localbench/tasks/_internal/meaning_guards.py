"""Wąskie kontrole kilku znanych sprzecznych twierdzeń, nie parser semantyki."""
import re
from localbench.util import fold_diacritics

def wrap(base,case):
    patterns={
      'try': (r'\btry\b[^.;\n]{0,80}\b(?:always|invariably)\b[^.;\n]{0,35}\b(?:previous|past)\b',
              r'\btry\b[^.;\n]{0,80}\bzawsze\b[^.;\n]{0,35}\b(?:wczesniej|przeszlosc\w*)\b'),
      'hedge': (r'\bcontributes?\s+to\b[^.;\n]{0,100}\bnever\s+implies\s+(?:any\s+)?causal\b',
                r'\bcontributes?\s+to\b[^.;\n]{0,100}\b(?:only|merely)\s+correlation\b'),
      'generic': (r'\bindefinite\s+singular\b[^.;\n]{0,35}\balways\s+(?:wrong|incorrect|ungrammatical)\b[^.;\n]{0,35}\bgeneric',),
    }
    def ev(text,reference=''):
        score,detail=base(text,reference)
        body=fold_diacritics(text or '').lower()
        bad=False
        for pattern in patterns[case]:
            for match in re.finditer(pattern,body):
                prefix=body[max(0,match.start()-80):match.start()]
                # Wybrane jawne oznaczenie cytatu jako nieprawdziwego.
                disclaimed=bool(re.search(r'(?:false\s+claim|incorrect\s+claim|wrong\s+claim|falszywe\s+twierdzenie|bledne\s+twierdzenie|it\s+is\s+false\s+that)\s*:?\s*[\"\'„“]*\s*$',prefix))
                if not disclaimed: bad=True

        return (min(score,.5),'rozpoznana wybrana sprzeczność | '+detail) if bad else (score,detail)
    return ev
