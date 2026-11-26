"""Wiedza o LLM i AI: architektury, trening, inferencja, RAG, ewaluacja, bezpieczeństwo."""
from __future__ import annotations

import re

from . import Task, register
from ._ext import kw, kw_negacja, num, num_any, has_num
from ._llm_model_review import model_comparison
from ..util import fold_diacritics

_T: list[Task] = []


def _json_output_techniques(text: str, reference: str = '') -> tuple[float, str]:
    """Count distinct mechanisms, not names of APIs or repeated cues."""
    body = fold_diacritics((text or '').casefold()).replace('`', '').replace('**', '')
    methods = []
    for line in (line.strip() for line in body.splitlines() if line.strip()):
        json_syntax = re.search(r'\b(?:json|json_schema|gramatyk\w* formaln\w*)\b', line)
        decoding_step = re.search(r'\b(?:dekod\w*|token\w*|logit\w*|generacj\w*)\b', line)
        restricted_api = re.search(r'\b(?:gbnf|constrained decoding|structured outputs?)\b', line)
        restriction = re.search(
            r'(?<!nie )\b(?:strict|mask\w*|blok\w*|dopuszcz\w*|ogranicz\w*|wymusz\w*)\b', line,
        )
        decode = json_syntax and restriction and (decoding_step or restricted_api)
        serialize = re.search(
            r'\b(?:json\.(?:stringify|dumps)|serializ\w*[^.!?]{0,75}\bjson\b|'
            r'json\b[^.!?]{0,75}\bserializ\w*)', line,
        )
        parse = re.search(
            r'\b(?:json\.(?:parse|loads)|parser\w*|parsuj\w*|parsow\w*|walid\w*|sprawdz\w*|validat\w*)\b', line,
        ) and re.search(
            r'\b(?:json|json_schema|skladni\w*)\b', line,
        ) and re.search(
            r'\b(?:odrzuc\w*|ponow\w*|retry|fallback|awaryjn\w*|nie (?:zwrac|przekaz)\w*|'
            r'(?:tylko|wylacznie)\s+poprawn\w*|zwroc\w*\s+blad)\b', line,
        ) and not re.search(
            r'(?<!nie )\b(?:zwroc|zwracaj|przekaz)\s+(?:oryginal|surow\w*)'
            r'[^.!?]{0,50}\b(?:bled\w*|niepoprawn\w*)', line,
        )
        guide = re.search(r'\b(?:promp(?:t\w*|cie)|poleceni\w*|instrukcj\w*|few.shot)\b', line) and re.search(
            r'\bjson\b|\bjson_schema\b', line,
        ) and re.search(r'\b(?:format\w*|schemat\w*|przyklad\w*|wylacznie|tylko)\b', line)

        matched = [name for name, found in (
            ('dekodowanie', decode), ('serializacja', serialize), ('walidacja', parse), ('prompt', guide),
        ) if found]
        # Jeden wiersz może opisywać kilka etapów, ale liczy się jako jedna technika.
        methods.append(matched[0] if matched else None)

    distinct = len(set(methods) - {None})
    first_is_guard = bool(methods and methods[0] not in (None, 'prompt'))
    full = len(methods) == distinct == 3 and first_is_guard
    detail = f'techniki={methods} | na początku zabezpieczenie={first_is_guard}'
    return (1.0 if full else min(distinct / 3, 0.6)), detail


def fill() -> None:
    register(_T)


_T += [
    Task(key="llm-tokenizacja", domain="llm", difficulty=1, lang="pl", title="LLM: tokenizacja",
         prompt=("Wyjaśnij w 3 zdaniach, czym jest token w modelach językowych i dlaczego koszt/czas odpowiedzi "
                 "liczy się w tokenach, a nie w znakach. Podaj przybliżoną relację token/znak dla angielskiego."),
         max_tokens=400,
         evaluator=kw([("podjednostka", ["podjednostk", "fragment", "kawałek", "kawalek", "cząstk", "czastk", "subword", "BPE"]),
                       ("koszt/czas", ["koszt", "cena", "czas", "t/s", "wolniej", "szybkość"]),
                       ("relacja", ["4", "~4", "około 4", "0.75", "⅘", "trzy czwarte"])]),
         expect="Token = podjednostka tekstu (BPE/subword). Koszt i czas liczone per token, bo model przetwarza "
                "tokeny, nie znaki. Dla angielskiego ~4 znaki na token (0,75 słowa na token)."),
    Task(key="llm-temperatura", domain="llm", difficulty=1, lang="pl", title="LLM: temperatura i top-p",
         prompt=("Czym różni się `temperature` od `top_p` w próbkowaniu tokenów? Kiedy ustawić temperature=0? "
                 "Maksymalnie 3 zdania."),
         max_tokens=700,
         evaluator=kw([("temperatura skaluje", ["skaluje", "logit", "rozkład", "rozkad", "ostrość", "ostrosc", "spłaszcza", "splaszcza"]),
                       ("top-p obcina", ["obcina", "ogon", "najbardziej prawdopodobn", "dystrybuant", "cumulative", "nucleus"]),
                       ("temp 0 deterministyczne", ["temperature=0", "temperature = 0", "temp 0", "temp=0",
                                                    "determinist", "greedy", "zachłann", "zachłan", "powtarzaln"])]),
         expect="Temperatura skaluje logity (dzieli przez T) i zmienia ostrość rozkładu; top-p obcina ogon do "
                "zbioru o skumulowanym prawdopodobieństwie p. temperature=0 = greedy/deterministyczne."),
    Task(key="llm-kontekst-okno", domain="llm", difficulty=2, lang="pl", title="LLM: okno kontekstu",
         prompt=("Model ma okno 8k tokenów. Prompt ma 7000 tokenów, a odpowiedź ma zająć 2000 tokenów. "
                 "Co się stanie i jak to naprawić? Podaj 2 rozwiązania techniczne."),
         max_tokens=550,
         evaluator=kw([("przekroczenie", ["przekrocz", "ucięc", "uciec", "obcięc", "obciec", "nie zmieści", "nie zmiesci",
                                          "braknie", "brak miejsca", "nie starczy"]),
                       ("rozw1: chunking/streszczenie", ["chunk", "streszcz", "podziel", "skróć prompt", "skroc prompt", "rag"]),
                       ("rozw2: więcej kontekstu/krótsza odpowiedź", ["zwiększ", "zwieksz", "większ", "wieksz", "ctx", "n_ctx", "krótsz", "krotsz"])]),
         expect="Braknie miejsca: 7000+2000 > 8192, odpowiedź zostanie ucięta (albo prompt obcięty na początku). "
                "Naprawa: skrócenie/streszczenie promptu lub chunking/RAG, ewentualnie większe okno (n_ctx)."),
    Task(key="llm-kwantyzacja", domain="llm", difficulty=2, lang="pl", title="LLM: kwantyzacja GGUF",
         prompt=("Porównaj Q4_K_M i Q8_0 w GGUF: co zyskujesz, co tracisz, kiedy wybrać który. "
                 "Podaj przybliżony rozmiar 7B w obu formatach."),
         max_tokens=600,
         evaluator=kw([("q4 mniejszy", ["mniejsz", "4 bit", "4-bit", "~4", "4.5", "4,5", "3.8", "3,8", "4 gb"]),
                       ("q8 większy/dokładniejszy", ["dokładn", "dokadn", "lepsz", "8 bit", "8-bit", "~8", "8.5", "7.1", "7,1", "7.7", "7,7", "8 gb"]),
                       ("rozmiar 7B", ["3.8", "3,8", "4.1", "4,1", "7.5", "7,5", "7.7", "7,7", "4 GB", "8 GB"])]),
         expect="Q4_K_M: ~3.8-4.1 GB dla 7B, szybszy, minimalne straty jakości. Q8_0: ~7.1-7.7 GB, praktycznie "
                "bezstratny, wolniejszy i więcej RAM. Q4 gdy brakuje pamięci; Q8 gdy jakość krytyczna."),
    Task(key="llm-rag", domain="llm", difficulty=2, lang="pl", title="LLM: RAG — pipeline",
         prompt=("Opisz pipeline RAG w 4 krokach (od dokumentów do odpowiedzi) i wskaż dwa najczęstsze powody, "
                 "dla których RAG zwraca złe odpowiedzi."),
         max_tokens=500,
         # WADA #83: samo `kw()` dawało 1.0 odpowiedzi „RAG nie ma chunkingu,
         # nie używa embeddingów, halucynacje nie istnieją". Zmierzona regresja
         # z oceny zewnętrznej P0; `kw_negacja` odrzuca zaprzeczenie pojęć.
         evaluator=kw_negacja([("chunking", ["chunk", "dziel", "podział", "podzial"]),
                       ("embeddingi", ["embedding", "wektor", "embe"]),
                       ("wyszukiwanie", ["wyszuk", "retriev", "podobn", "similarity", "vektor", "faiss"]),
                       ("generowanie", ["generuj", "prompt", "kontekst", "llm odpowiad"]),
                       ("błąd1", ["chunk", "podział", "podzial", "zły retrieval", "zly retrieval", "nie trafia"]),
                       ("błąd2", ["halucyn", "brak kontekstu", "za dużo", "za duzo", "szum"])]),
         expect="Chunking → embeddingi → wyszukiwanie top-k → wstrzyknięcie kontekstu do promptu i generacja. "
                "Typowe błędy: zły podział na chunki (kontekst rozcięty) i słaby retrieval (nie trafia w potrzebny "
                "fragment), plus halucynacje gdy kontekst nie zawiera odpowiedzi."),
    Task(key="llm-lora", domain="llm", difficulty=3, lang="pl", title="LLM: LoRA i QLoRA",
         prompt=("Czym jest LoRA i czym różni się od pełnego fine-tuningu? Co dodatkowo robi QLoRA? "
                 "Podaj dwie liczby: typowy rangi `r` i redukcję liczby trenowanych parametrów."),
         max_tokens=500,
         evaluator=kw([("niskorzędowe", ["niskorzęd", "niskorzed", "low-rank", "rangi", "ranga", "A i B", "AB"]),
                       ("zamrożone wagi", ["zamraż", "zamraz", "nie zmienia", "freeze", "bazow"]),
                       ("qlora kwantyzuje", ["4 bit", "4-bit", "kwantyz", "nf4", "quantiz"]),
                       ("ranga", ["8", "16", "32", "r=8", "r=16"]),
                       ("redukcja", ["1%", "0.1%", "0,1%", "mniej niż", "mniej niz", "procent"])]),
         expect="LoRA dodaje niskorzędowe macierze A i B do wybranych warstw i trenuje tylko je, zostawiając "
                "bazowe wagi zamrożone. QLoRA dodatkowo kwantyzuje bazę do 4 bitów (NF4) i trenuje adaptery "
                "w wyższej precyzji. Typowo r=8..16, trenuje się <1% parametrów."),
    Task(key="llm-uwaga", domain="llm", difficulty=3, lang="pl", title="LLM: attention i złożoność",
         prompt=("Dlaczego mechanizm self-attention ma złożoność O(n²) względem długości sekwencji i co robi "
                 "FlashAttention? Jedno zdanie na każdy punkt."),
         max_tokens=450,
         evaluator=kw([("n^2", ["n²", "n^2", "kwadrat", "par", "każdy z każdym", "kazdy z kazdym", "parow"]),
                       ("pamięć", ["pamięc", "pamiec", "macierz", "attention matrix", "materializ"]),
                       ("flashattention", ["błysk", "flash", "sram", "tiling", "kafelk", "io-aware", "nie materializuje"])]),
         expect="Każdy token porównywany z każdym, więc macierz uwagi ma n² elementów (czas i pamięć). "
                "FlashAttention liczy attention w kaflach (tiling), trzymając bloki w SRAM, i nie materializuje "
                "pełnej macierzy n² w HBM."),
    Task(key="llm-halucynacje", domain="llm", difficulty=2, lang="pl", title="LLM: halucynacje",
         prompt=("Wyjaśnij mechanizm powstawania halucynacji w LLM (1 zdanie) i podaj 3 praktyczne sposoby "
                 "ograniczania ich w aplikacji."),
         max_tokens=450,
         evaluator=kw([("mechanizm", ["statystyczn", "prawdopodob", "przewiduj", "następny token", "nastepny token",
                                      "nie ma wiedzy", "nie wie", "luka"]),
                       ("sposób 1", ["rag", "kontekst", "źródł", "zrodl", "cytat", "citation"]),
                       ("sposób 2", ["temperatur", "temp", "greedy", "decoding", "próbkowan", "probkowan"]),
                       ("sposób 3", ["walidac", "sprawdz", "weryfik", "test", "guardrail", "ewaluac", "abstynenc"])]),
         expect="Model przewiduje najbardziej prawdopodobny token, a nie sprawdza faktów — przy lukach w wiedzy "
                "generuje plausible brzmiące bzdury. Ograniczanie: RAG z cytowaniem źródeł, niska temperatura/"
                "greedy, walidacja odpowiedzi + instrukcja abstynencji („nie wiem, gdy brak danych”)."),
    Task(key="llm-kv-cache", domain="llm", difficulty=3, lang="pl", title="LLM: KV cache i prefill",
         prompt=("Wyjaśnij rolę KV cache w generacji i dlaczego prefill jest liczony inaczej niż decode. "
                 "Jak `-fa` (flash attention) i `-b/-ub` wpływają na te fazy w llama.cpp?"),
         max_tokens=900,
         evaluator=kw([("kv cache", ["kv", "cache", "kluczy i wartości", "kluczy i wartosci", "pamięc podręczn", "pamiec podreczn"]),
                       ("prefill równoległy", ["równolegl", "rownolegl", "batch", "wszystkie tokeny naraz", "macierz"]),
                       ("decode sekwencyjny", ["sekwencyjn", "jeden token", "po jednym", "autoregres", "kolejno", "token po tokenie", "po kolei"]),
                       ("fa/batch", ["fa", "flash", "batch", "-b", "ub", "kafelk"])]),
         expect="KV cache przechowuje klucze i wartości poprzednich tokenów. Prefill przetwarza wiele "
                "pozycji równolegle, decode generuje token po tokenie. Flash Attention może ograniczać ruch "
                "pamięci; -b i -ub wyznaczają maksymalny batch logiczny i fizyczny mikro-batch. "
                "Wpływ na szybkość i pamięć zależy od modelu, sprzętu i konfiguracji."),
    Task(key="llm-ewaluacja", domain="llm", difficulty=3, lang="pl", title="LLM: benchmarki i ich pułapki",
         prompt=("Dlaczego wyniki benchmarków LLM bywają zawyżone? Wymień 3 zjawiska (po jednym zdaniu każde) "
                 "i podaj, jak temu przeciwdziałać w domowym benchmarku."),
         max_tokens=500,
         evaluator=kw([("kontaminacja", ["kontaminac", "wyciek", "leak", "train", "treningu", "dane testowe"]),
                       ("overfit do formatu", ["overfit", "przeucz", "format", "prompt engineering", "few-shot"]),
                       ("dobór/zakres", ["dobór", "dobor", "selekcj", "cherry", "wybór", "wybor", "variance", "wariancj", "mała próba", "mala proba"]),
                       ("przeciwdziałanie", ["izolac", "śwież", "swiez", "nowe zadania", "prywatn", "held-out", "powtarzaj", "seed", "determinist"])]),
         expect="(1) Kontaminacja: zadania testowe były w danych treningowych; (2) overfitting do formatu promptu/"
                "few-shotów; (3) cherry-picking i wariancja przy małej próbie. Przeciwdziałanie: świeże/izolowane "
                "zadania, powtarzalne seeds i temperature 0, raportowanie wszystkich wyników, a nie najlepszych."),
    Task(key="llm-moe", domain="llm", difficulty=3, lang="pl", title="LLM: Mixture of Experts",
         prompt=("Czym jest MoE? Wyjaśnij, dlaczego liczba parametrów aktywnych jest mniejsza niż całkowita "
                 "i jaki to ma wpływ na wymagania RAM/VRAM w llama.cpp (flaga `-ncmoe`)."),
         max_tokens=500,
         evaluator=kw([("router", ["router", "bram", "gate", "ekspert", "expert"]),
                       ("top-k", ["top-k", "top k", "najlepsz", "kilku ekspert", "2 z"]),
                       ("aktywne mniejsze", ["aktywn", "mniejsz", "nie wszystkie", "częś", "czesc"]),
                       ("ram", ["ram", "vram", "pamięc", "pamiec", "offload", "ncmoe", "gguf"])]),
         expect="MoE ma wielu ekspertów, ale router wybiera top-k (np. 2) na token, więc aktywne parametry to "
                "ułamek całości — szybciej przy tej samej pamięci na wagi (całość nadal musi być w RAM/VRAM). "
                "W llama.cpp -ncmoe przenosi warstwy ekspertów na CPU, gdy VRAM nie mieści całego modelu."),
    Task(key="llm-bezpieczenstwo", domain="llm", difficulty=2, lang="pl", title="LLM: prompt injection",
         prompt=("Zdefiniuj prompt injection (1 zdanie) i podaj 3 zabezpieczenia aplikacji, która wstawia treści "
                 "z internetu do promptu. Jedno konkretne rozwiązanie na linię."),
         max_tokens=450,
         evaluator=kw([("definicja", ["instrukcj", "wtre", "w treści", "w tresci", "nadpisa", "omija", "użytkownik", "uzytkownik"]),
                       ("osobne konteksty", ["oznacz", "delimiter", "separator", "<data>", "tag", "rol"]),
                       ("walidacja wyjścia", ["walidac", "sprawdz", "filter", "allowlist", "schema"]),
                       ("minimalne uprawnienia", ["uprawnien", "least privilege", "zakres", "izolac", "sandbox"])]),
         expect="Prompt injection: treść (np. ze strony) zawiera instrukcje, które próbują nadpisać instrukcje "
                "systemowe i zmusić model do innego działania. Zabezpieczenia: wyraźne wydzielenie treści "
                "nabywanej (delimitery/role), walidacja i filtrowanie wyjścia, minimalne uprawnienia narzędzi "
                "(model nie wykonuje dowolnego kodu)."),
    Task(key="llm-fine-tune-vs-rag", domain="llm", difficulty=2, lang="pl", title="LLM: fine-tuning vs RAG",
         prompt=("Kiedy wybrać fine-tuning, a kiedy RAG? Podaj po dwa kryteria i wskaż, co jest tańsze "
                 "przy zmianach wiedzy."),
         max_tokens=1000,
         evaluator=kw([("fine-tune: styl/zachowanie", ["styl", "format", "zachowan", "ton", "struktur", "szablon"]),
                       ("rag: wiedza/aktualność", ["wiedz", "aktualn", "dokument", "śwież", "swiez", "fakt"]),
                       ("rag tańszy", ["rag", "tańsz", "tansz", "szybsz", "bez treningu", "bez antren"])]),
         expect="Fine-tuning gdy trzeba zmienić zachowanie/styl/format wyjścia, a nie gdy zmieniają się fakty. "
                "RAG gdy potrzebna jest aktualna, weryfikowalna wiedza z dokumentów. Przy zmianach wiedzy RAG "
                "jest tańszy — wystarczy podmienić indeks, bez trenowania."),
    Task(key="llm-json-out", domain="llm", difficulty=2, lang="pl", title="LLM: wymuszanie JSON-a",
         prompt=("Aplikacja z modelem językowym nie może przekazać użytkownikowi niepoprawnego składniowo JSON-a. "
                 "Podaj trzy różne techniki, po jednej na linię, i krótko opisz działanie każdej. "
                 "Zacznij od techniki, która może zagwarantować, że błędny JSON nie trafi do użytkownika."),
         max_tokens=700,
         evaluator=_json_output_techniques,
         solution=("Waliduj kompletne wyjście ścisłym parserem JSON i odrzuć je przy błędzie, ewentualnie ponów generację.\n"
                   "Ogranicz dekodowanie do tokenów zgodnych z gramatyką JSON; nie wysyłaj uciętych odpowiedzi.\n"
                   "W prompcie opisz format JSON i pokaż przykład; to zwiększa szansę, ale nie gwarantuje poprawności.")),
    Task(key="llm-embeddingi", domain="llm", difficulty=2, lang="pl", title="LLM: embeddingi i podobieństwo",
         prompt=("Do czego służą embeddingi i dlaczego cosine similarity, a nie odległość euklidesowa? "
                 "Podaj wzór na cosine (w tekście)."),
         max_tokens=550,
         evaluator=kw([("embedding", ["embedding", "wektor", "reprezentacj", "semantyczn"]),
                       ("cosine", ["cosine", "kosinus", "kąt", "kat", "unormow", "norm"]),
                       ("wzór", ["dot", "iloczyn skalarny", "iloczyn", "||a||", "|a|", "norm", "(a·b)", "a*b"])]),
         expect="Embeddingi to wektory reprezentujące znaczenie tekstu; podobieństwo semantyczne mierzy się "
                "cosine, bo kierunek wektora niesie znaczenie, a długość bywa artefaktem (cosine jest "
                "niewrażliwe na skalę). cos(a,b) = (a·b) / (||a||·||b||)."),
    Task(key="llm-rozmiar-vs-jakosc", domain="llm", difficulty=2, lang="pl", title="LLM: rozmiar a jakość na CPU",
         prompt=("Masz CPU i 16 GB RAM. Porównaj 3B Q8 i 7B Q4, ale nie podano nazw modeli ani "
                 "docelowych zadań. Czy można wskazać jednoznacznego zwycięzcę? Wyjaśnij kompromis "
                 "jakości i prędkości oraz jak podjąć decyzję. Odpowiedz w 2–3 zdaniach."),
         max_tokens=400,
         evaluator=model_comparison,
         expect="Bez konkretnych modeli i zadań nie ma uniwersalnego wyboru; jakość i szybkość należy zmierzyć na docelowym CPU."),
    Task(key="llm-liczenie-tokenow", domain="llm", difficulty=2, lang="pl", title="LLM: szacowanie kosztu",
         prompt=("Prompt ma 3200 tokenów, odpowiedź 800 tokenów. Model generuje 25 tok/s, prefill 400 tok/s. "
                 "Ile potrwa odpowiedź (bez narzutu)? Podaj wynik w sekundach z dokładnością do 0,1 s."),
         max_tokens=350,
         evaluator=has_num(40.0, 0.5, need_words=["s", "sekund", "prefill", "tok/s"]),
         expect="Prefill: 3200/400 = 8 s; decode: 800/25 = 32 s; razem 40 s."),
    Task(key="llm-top-k-nucleus", domain="llm", difficulty=3, lang="pl", title="LLM: top-k vs nucleus",
         prompt=("Model ma rozkład: A=0.5, B=0.3, C=0.15, D=0.05. Dla top_p=0.85 wskaż zbiór tokenów "
                 "dopuszczonych do próbkowania (najmniejszy prefiks) i uzasadnij jednym zdaniem. "
                 "Format: `Zbiór: A, B, ...`."),
         max_tokens=350,
         evaluator=kw([("zbiór", ["a, b, c", "a,b,c", "ab c"]), ("uzasadnienie", ["0.95", "0,95", "0.8", "0,8", "kumulac", "suma"])]),
         expect="Zbiór: A, B, C — skumulowane prawdopodobieństwo A+B = 0.8 < 0.85, więc trzeba dodać C (0.95 ≥ 0.85). "
                "D to już ogon odcięty przez nucleus."),
    Task(key="llm-mit-apache", domain="llm", difficulty=3, lang="pl", title="LLM: licencje modeli",
         prompt=("Czym różni się licencja Apache 2.0 od Meta Llama 3 Community License (18 kwietnia 2024) w praktyce wdrożenia komercyjnego? "
                 "Podaj dwie konkretne różnice i jedno ograniczenie Llamy."),
         max_tokens=800,
         evaluator=kw([("apache permisywna", ["permisywn", "swobodn", "bez ogranicze", "komercyjn", "patent"]),
                       ("llama klauzula", ["klauzul", "miesięczn", "miesieczn", "umow", "umowa z meta", "700 mln"]),
                       ("ograniczenie", ["użytkownik", "uzytkownik", "zakaz", "nie wolno", "marketing", "nazw"])]),
         expect=("Apache 2.0 jest permisywna i udziela licencji patentowej; nakłada też m.in. obowiązki "
                 "dotyczące zachowania licencji i informacji o prawach. Meta Llama 3 ma odrębne warunki. "
                 "Jeśli w dniu wydania wersji liczba aktywnych miesięcznie użytkowników produktów lub usług "
                 "licencjobiorcy lub podmiotów powiązanych przekroczyła 700 mln w poprzednim miesiącu "
                 "kalendarzowym, trzeba wystąpić do Meta o licencję i uzyskać zgodę przed korzystaniem. "
                 "Przy udostępnianiu stosuje się m.in. oznaczenie Built with Meta Llama 3 i zasady użycia.")),
    Task(key="llm-speculative", domain="llm", difficulty=3, lang="pl", title="LLM: speculative decoding",
         prompt=("Na czym polega speculative decoding? Kiedy przynosi zysk, a kiedy szkodzi? "
                 "Odpowiedź w maksymalnie 4 zdaniach."),
         max_tokens=400,
         evaluator=kw([("draft", ["draft", "projekt", "mały model", "maly model", "asysten", "spekul"]),
                       ("weryfikacja", ["weryfik", "sprawdz", "akcept", "odrzuc", "równolegle", "rownolegle"]),
                       ("zysk", ["zgodn", "podobn", "trafnoś", "trafnos", "akceptac"]),
                       ("strata", ["odrzucan", "niska trafnoś", "niska trafnos", "gorszy draft", "obciąż", "obciaz",
                                  "szkodzi", "nie opłaca", "nie oplaca", "mniej trafn", "słabo trafia"])]),
         expect="Mały model (draft) generuje kilka tokenów, a duży weryfikuje je jednym przejściem równolegle, "
                "akceptując zgodne. Zysk rośnie, gdy draft trafia (wysoka akceptacja, podobny rozkład). "
                "Szkodzi, gdy draft jest nietrafny (dużo odrzuceń, dodatkowy koszt) lub gdy wąskim gardłem "
                "jest pamięć, nie moc obliczeniowa."),
]
