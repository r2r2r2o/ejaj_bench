"""Wąskie kontrolery etykiet i kształtu dla wybranych zadań shardu 08.

Nie są parserem ogólnej odpowiedzi ani dowodem semantycznym. Obsługiwane są
jawne formaty z polecenia; niejednoznaczna składnia może otrzymać za mało.
"""
import ast,re
from localbench.util import fold_diacritics

def norm(s):return fold_diacritics(s or '').lower().replace('−','-').replace('₂','2').replace('₃','3')
def score(flags):return sum(flags)/len(flags),'kryteria='+str(flags)+' (ograniczone dopasowanie etykiet)'

def numbered(text,ids):
 s=norm(text); found={}
 # Each numbered field ends at the next label, newline or end; comma stays in
 # the field so decimal punctuation and explanatory text remain available.
 pattern=r'(?<![\w(])('+ '|'.join(map(str,ids)) +r')\s*[).:]\s*'
 ms=list(re.finditer(pattern,s))
 for i,m in enumerate(ms):
  val=s[m.end():ms[i+1].start() if i+1<len(ms) else len(s)].strip(' ,;\n')
  k=int(m.group(1))
  if k in found:found[k]='' # ambiguous duplicated labels are not accepted
  else:found[k]=val
 return found

def http_codes(text,_=''):
 s=norm(text);blocks={}
 matches=list(re.finditer(r'(?m)^\s*(301|401|403|429)\s*:\s*',s))
 for i,m in enumerate(matches):
  code=m.group(1);v=s[m.end():matches[i+1].start() if i+1<len(matches) else len(s)]
  blocks[code]=v if code not in blocks else ''
 tests={'301':r'przekierow|redirect|(?:stale|trwale).{0,50}przenies|przenies.{0,50}(?:stale|trwale)',
        '401':r'uwierzyteln|authenticat|logowan|zalog',
        '403':r'uprawn|zabron|dostep|forbidden','429':r'limit|zbyt wiele|too many'}
 flags=[bool(re.search(tests[k],blocks.get(k,''))) and bool(re.search(r'np\.|przyklad|gdy|kiedy|jesli|uzytkownik|klient|serwer|adres|url|zasob',blocks.get(k,''))) for k in tests]
 a=blocks.get('401','')
 # Uwierzytelnienie musi być brakujące, niepoprawne lub wymagane;
 # samo słowo nie odróżnia 401 od poprawnie uwierzytelnionego klienta.
 aok=bool(re.search(r'(?:brak|bez|niepoprawn|nieprawidlow|wymag\w*|nie\s+(?:ma|podan|jest|uwierzyteln))[^.;\n]{0,55}(?:uwierzyteln|authenticat|logowan|token)',a) or re.search(r'(?:uwierzyteln|authenticat|logowan)[^.;\n]{0,35}(?:wymag|brak|niepoprawn|nieprawidlow)',a))
 flags[1]=flags[1] and aok
 value,detail=score(flags)
 bad=bool(re.search(r'uwierzyteln\w*\s+(?:jest\s+)?poprawn\w*',a))
 return (min(value,.5) if bad else value),detail

def complexity(text,_=''):
 s=norm(text); ms=list(re.finditer(r'(?<![\w(])([123])\s*[).:]\s*',s)); fields={1:[],2:[],3:[]}
 for i,m in enumerate(ms):fields[int(m.group(1))].append(s[m.end():ms[i+1].start() if i+1<len(ms) else len(s)])
 expected={1:r'o\(log(?:2|_2)?\(?n\)?\)',2:r'o\(n\)',3:r'o\(1\)'}
 flags=[]
 for i in (1,2,3):
  hits=[set(re.findall(r'o\((?:log(?:2|_2)?\(?n\)?|n|1)\)',part.replace(' ',''))) for part in fields[i]]
  wanted=re.compile(expected[i])
  def matches(part,h):
   if not h or not any(wanted.fullmatch(x) for x in h):return False
   if all(wanted.fullmatch(x) for x in h):return True
   # dict's expected average and worst case may both be explicitly stated.
   return i==3 and h=={'o(1)','o(n)'} and 'sredni' in part and 'najgorsz' in part
  flags.append(bool(hits) and all(matches(part,h) for part,h in zip(fields[i],hits)))
 return score(flags)

def rank(text,_=''):
 from decimal import Decimal,InvalidOperation
 s=norm(text);markers=list(re.finditer(r'\b(?:rzad|rank)\s*[:=]\s*',s));values=[]
 for m in markers:
  number=re.match(r'([-+]?\d+(?:[.,]\d+)?)(?!\w|[.,]\d)',s[m.end():])
  if not number:return 0.,'niepoprawna lub niejednoznaczna wartość rzędu'
  try:values.append(Decimal(number.group(1).replace(',','.')))
  except InvalidOperation:return 0.,'niepoprawna wartość rzędu'
 return (1.,'rząd 2') if values and all(x==2 for x in values) else (0.,'brak jednoznacznego rzędu 2 w żądanym formacie')

def identity(text,_=''):
 s=norm(text).replace('`','')
 rows=r'\[\s*\d+(?:\s*,\s*\d+)*\s*\]'
 matrices=re.findall(r'\[\s*'+rows+r'(?:\s*,\s*'+rows+r')+\s*\]',s)
 if matrices:
  identity_ok=all(re.sub(r'\s+', '', m)=='[[1,0,0],[0,1,0],[0,0,1]]' for m in matrices)
 else:
  identity_ok=bool(re.search(r'(?:przekatn|diagonal).{0,55}(?:jedyn|\b1\b)|(?:jedyn\w*|\b1\b).{0,35}przekatn',s)
                   and re.search(r'(?:poza|pozostale|inne).{0,35}(?:zer|\b0\b)|(?:zer\w*|\b0\b).{0,35}poza',s))
 flags=[identity_ok, bool(re.search(r'\ba\s*[·*×]?\s*i\s*_?3?\s*=\s*a\b(?=\s*(?:$|[.!,;\n(]))',s))]
 return score(flags)

def labeled_matrices(text,_='',mode='both'):
 s=norm(text).replace('ᵀ','t');labels={'ab':r'a\s*[·*]?\s*b\s*=\s*','ba':r'b\s*[·*]?\s*a\s*=\s*','at':r'a\s*(?:t|\^t|transpose)\s*=\s*'}
 def get(label):
  matches=list(re.finditer(labels[label],s))
  if len(matches)!=1:return None
  match=matches[0];rest=s[match.end():]
  other=re.search(r'(?:a\s*[·*]?\s*b|b\s*[·*]?\s*a|a\s*(?:t|\^t|transpose))\s*=',rest)
  if other:rest=rest[:other.start()]
  # Accept an intermediate expression followed by its concrete result; the
  # last literal matrix in this label's own region is the asserted result.
  values=[]
  for candidate in re.findall(r'\[\s*\[[^\[\]]*\](?:\s*,\s*\[[^\[\]]*\])+\s*\]',rest):
   try: values.append(ast.literal_eval(candidate))
   except (ValueError,SyntaxError): pass
  return values[-1] if values else None
 if mode=='both':return score([get('ab')==[[2,1],[4,3]],get('ba')==[[3,4],[1,2]]])
 if mode=='mul':return score([get('ab')==[[19,22],[43,50]]])
 return score([get('at')==[[1,4],[2,5],[3,6]]])

def planets(text,_=''):
 s=norm(text);m=re.search(r'\bplanety\s*:\s*([^\n]+)',s)
 if not m:return 0.,'brak etykiety Planety'
 tokens=[x.strip(' \t.!') for x in m.group(1).split(',')]
 correct=['merkury','wenus','ziemia','mars','jowisz','saturn','uran','neptun']
 return (1.,'poprawna kolejność') if tokens==correct else (0.,'niepoprawna kolejność lub dodatkowa pozycja')

def water(text,_=''):
 s=norm(text);f=re.findall(r'\bwzor\s*:\s*([^;\n]+?)(?=\s*,\s*masa\s*:|;|\n|$)',s)
 masses=re.findall(r'\bmasa\s*:\s*([+-]?\s*\d+(?:[.,]\d+)?)\s*(?:u|da)\b',s)
 formula=bool(f) and len(f)==len(re.findall(r'\bwzor\s*:',s)) and all(re.match(r'^\s*h\s*2\s*o\b(?!\s*\d)',x) and not re.search(r'\b(?:lub|albo|czy)\b',x.split('(')[0]) for x in f)
 try: mass=bool(masses) and len(masses)==len(re.findall(r'\bmasa\s*:',s)) and all(float(re.sub(r'\s+','',x).replace(',','.'))==18 for x in masses)
 except ValueError:mass=False
 return score([formula,mass])

def geography(text,_=''):
 f=numbered(text,[1,2,3]);flags=[];ambiguous=False
 for i,p in [(1,'wisla'),(2,'rysy'),(3,'sniardwy')]:
  block=f.get(i,'').strip()
  prefix=block.split('(')[0]
  alternative=bool(re.search(r'\b(?:lub|albo|czy)\b',prefix));ambiguous=ambiguous or alternative
  flags.append(bool(re.match(r'^'+p+r'\b',block)) and not alternative)
 value,detail=score(flags)
 return (min(value,.5) if ambiguous else value),detail

def year_bits(text,_=''):
 s=norm(text).replace('×','x').replace('·','x')
 parts={}
 markers=list(re.finditer(r'(?<!\w)([abcd])\s*[).:]\s*',s))
 for i,m in enumerate(markers):
  k=m.group(1);v=s[m.end():markers[i+1].start() if i+1<len(markers) else len(s)]
  parts[k]=v if k not in parts else ''
 a=parts.get('a','');b=parts.get('b','');c=parts.get('c','');d=parts.get('d','')
 rounded=bool(re.search(r'\b3[.,]2\s*(?:x|\*)\s*10\s*\^?\s*7\b|\b32\s*(?:000\s*000|000000)\b',a))
 bad=bool(re.search(r'\b3[.,]1\s*(?:x|\*)\s*10\s*\^?\s*7\b',a))
 ratio=bool(re.search(r'\b2\s*(?:razy|x)|dwukrot|podwaj',b))
 # Równości mają łączyć każdą potęgę z jej wartością, nie tylko zawierać
 # wszystkie trzy liczby w dowolnej kolejności. Lista bez równości jest
 # dopuszczona w kolejności wskazanej w pytaniu.
 vals=[r'1024',r'1\s*048\s*576',r'1\s*073\s*741\s*824']
 equations=list(re.finditer(r'2\s*\^\s*(10|20|30)\s*=\s*([\d ]+)',c))
 if equations:
  pairs=[(int(m.group(1)),int(re.sub(r'\s+','',m.group(2)))) for m in equations]
  powers=len(pairs)>=3 and all(v=={10:1024,20:1048576,30:1073741824}[k] for k,v in pairs) and set(k for k,_ in pairs)=={10,20,30}
 else:
  matches=[list(re.finditer(r'(?<!\d)'+v+r'(?!\d)',c)) for v in vals]
  powers=all(len(m)==1 for m in matches) and all(matches[i][0].start()<matches[i+1][0].start() for i in (0,1))
 explain=bool(re.search(r'1024|2\s*\^\s*10',d) and re.search(r'1000|10\s*\^\s*3',d) and re.search(r'kib|binarn',d))
 value,detail=score([rounded and not bad,ratio,powers,explain])
 return (min(value,.5) if bad else value),detail


def unit_conversions(text,_=''):
 s=re.sub(r'-\s+(?=\d)','-',norm(text).replace('−','-'))
 km=bool(re.search(r'\b735(?:[.,]5|[.,]49\d*|\b)|\b736\b',s))
 kib=bool(re.search(r'\b1024\b|2\s*\^\s*10',s))
 positive=bool(re.search(r'(?<![-\d])273[.,]15\s*(?:°|stopni)\s*c',s))
 temp=bool(re.search(r'-\s*273(?:[.,]15)?\b',s)) and not positive
 why=bool(re.search(r'binarn|2\s*\^\s*10|poteg',s))
 markers=list(re.finditer(r'(?<!\w)([abc])\s*[).:]\s*',s))
 if markers:
  parts={}
  for i,m in enumerate(markers):
   key=m.group(1);part=s[m.end():markers[i+1].start() if i+1<len(markers) else len(s)]
   parts[key]=part if key not in parts else ''
  km=bool(re.search(r'\b735(?:[.,]5|[.,]49\d*|\b)|\b736\b',parts.get('a','')))
  kib=bool(re.search(r'\b1024\b|2\s*\^\s*10',parts.get('b','')))
  temp=bool(re.search(r'-\s*273(?:[.,]15)?\b',parts.get('c',''))) and not positive
 negative_other=bool(re.search(r'-\s*(?:735(?:[.,]5|[.,]49\d*)?|736|1024|2\s*\^\s*10)\b',s))
 value,detail=score([km and not negative_other,kib and not negative_other,temp,why])
 return (min(value,.5) if positive or negative_other else value), detail


def units(text,_=''):
 f=numbered(text,[1,2,3]); checks=[(1,'1000'),(2,'3600'),(3,'1000')]
 flags=[];negative=False;conflict=False
 for i,v in checks:
  block=f.get(i,'')
  bad=bool(re.search(r'-\s*'+v+r'(?!\d)',block));negative=negative or bad
  # Pierwsza wartość jest odpowiedzią; późniejsze liczby mogą wyjaśniać
  # np. różnicę kB i KiB, ale jawna alternatywa jest niejednoznaczna.
  first=re.match(r'^\s*([+-]?\s*(?:\d{1,3}(?:[ \t\xa0\u202f]\d{3})+|\d+)(?:[.,]\d+)?)(?!\w|[.,]\d)',block)
  from decimal import Decimal,InvalidOperation
  try:equal=bool(first) and Decimal(re.sub(r'\s+','',first.group(1)).replace(',','.'))==Decimal(v)
  except InvalidOperation:equal=False
  alternatives=re.search(r'\b(?:lub|albo|czy)\b',block.split('(')[0])
  conflict=conflict or bool(first and not equal) or bool(alternatives)
  flags.append(equal and not bad and not alternatives)
 value,detail=score(flags)
 return (min(value,.5) if negative or conflict else value),detail


def labeled(text,labels):
 s=norm(text);result={}
 choices='|'.join(sorted((re.escape(x) for x in labels),key=len,reverse=True))
 ms=list(re.finditer(r'(?<!\w)('+choices+r')\s*:\s*',s))
 for i,m in enumerate(ms):
  k=m.group(1);v=s[m.end():ms[i+1].start() if i+1<len(ms) else len(s)]
  result[k]=v if k not in result else ''
 return result


def polish_cases(text,_=''):
 expected={'m':'kot','d':'kota','c':'kotu','b':'kota','n':'kotem','ms':'kocie','w':'kocie'}
 f=labeled(text,expected)
 flags=[bool(re.search(r'^\s*'+v+r'\b',f.get(k,''))) and not re.search(r'\b(?:lub|albo|czy)\b',f.get(k,'').split('(')[0]) for k,v in expected.items()]
 value,detail=score(flags)
 invalid=any(k in f and not ok for k,ok in zip(expected,flags))
 return (min(value,.5) if invalid else value),detail


def polish_parts(text,_=''):
 expected={'szybki':'przymiotnik','wczoraj':'przyslowek','dwa':'liczebnik'}
 f=labeled(text,expected)
 flags=[bool(re.search(r'^\s*'+v+r'\b',f.get(k,''))) and not re.search(r'\b(?:lub|albo|czy)\b',f.get(k,'').split('(')[0]) for k,v in expected.items()]
 value,detail=score(flags)
 ambiguous=any(re.search(r'\b(?:lub|albo|czy)\b',f.get(k,'').split('(')[0]) for k in expected)
 return (min(value,.5) if ambiguous else value),detail


def polish_antonyms(text,_=''):
 s=norm(text); checks=[('goracy',r'zimn|chlodn'),('ciezki',r'lekk'),('wczesnie',r'pozno'),('otwierac',r'zamykac|zamknac')]
 flags=[]
 for key,val in checks:
  m=re.search(r'\b'+key+r'\s*(?:[-–—:]|to)\s*([^\n,;]+)',s)
  flags.append(bool(m and re.search(val,m.group(1)) and not re.search(r'\bnie\s+(?:'+val+r')',m.group(1))))
 return score(flags)


def polish_spelling(text,_=''):
 s=(text or '').strip().casefold()
 words=[re.sub(r'^\s*\d+\s*[).:]\s*','',x).strip(' .;\t') for x in re.split(r'[,\n]',s) if x.strip()]
 target=['koń','mąż','hałas','żółw','wieża']
 return score([len(words)==5 and words[i]==v for i,v in enumerate(target)])


def polish_proofread(text,_=''):
 s=(text or '').strip().casefold().strip(' \t\r\n\"\'„”')
 ok=bool(re.fullmatch(r'wczoraj\s+poszedłem\s+do\s+sklepu\s+i\s+kupiłem\s+pięć\s+jabłek[.!]?',s))
 return (1.,'poprawne zdanie') if ok else (0.,'popraw zdanie z zachowaniem treści')


def polish_syntax(text,_=''):
 f=labeled(text,['podmiot','orzeczenie','dopelnienia'])
 return score([bool(re.search(r'\bdziewczynka\b',f.get('podmiot',''))),
               bool(re.search(r'\bpodarowala\b',f.get('orzeczenie',''))),
               bool(re.search(r'\bkolezance\b',f.get('dopelnienia','')) and re.search(r'\bksiazke\b',f.get('dopelnienia','')))])


def lock_senses(text,_=''):
 s=norm(text)
 groups=[r'budowl|zamek\s+krolewsk|twierdz|fortec|warown|rezydencj',
         r'drzwi|mechanizm\w*\s+(?:do\s+)?zamyk|kluczyk|klucz\w*\s+(?:do\s+)?zamk',
         r'suwak|zamek\s+blyskawiczn|odziez|kurtk|spodni',
         r'broni|bronia|karabin|pistolet|strzelb']
 n=sum(bool(re.search(p,s)) for p in groups)
 return (1.0 if n>=3 else n/4), f'rozpoznane grupy znaczeń={n} (ograniczona lista znaczeń)'


def science_three(text,_=''):
 s=norm(text); f=numbered(s,[1,2,3])
 if not f:
  lines=[x.strip() for x in s.splitlines() if x.strip()]
  f={i+1:x for i,x in enumerate(lines[:3])}
 # F0363: linie z '?' to pytania (prompt), nie odpowiedzi — „w” i „bilion”
 # z treści pytania dawały 2/3.
 f={k:(v if '?' not in v else '') for k,v in f.items()}
 a=bool(re.search(r'^\s*\(?\s*k\s*\)?(?:\s|[.,;]|$)',f.get(1,'')))
 b=bool(re.search(r'\b(?:wat|watt|w)\b',f.get(2,'')))
 cell=f.get(3,'')
 c=bool(re.search(r'bilion|(?<![-\d])10\s*(?:\^\s*13|¹³)|trylion|trillion',cell)) and not re.search(r'-\s*(?:\d+\s*[×x*]\s*)?10\s*(?:\^\s*13|¹³)',cell)
 return score([a,b,c])


def html_roles(text,_=''):
 s=norm(text);ms=list(re.finditer(r'<(head|header)>',s));part={}
 for i,m in enumerate(ms):
  k=m.group(1);v=s[m.end():ms[i+1].start() if i+1<len(ms) else len(s)]
  part[k]=v if k not in part else ''
 return score([bool(re.search(r'metadan|tytul|style|skrypt',part.get('head',''))),
               bool(re.search(r'naglowek|wprowadzen|widoczn|tytul\w*\s+sekcj',part.get('header','')))])
