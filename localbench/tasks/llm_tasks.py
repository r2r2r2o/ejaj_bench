"""Wiedza o LLM i AI: architektury, trening, inferencja, RAG, ewaluacja, bezpieczeństwo."""
from __future__ import annotations

import re

from . import Task, register
from ._ext import kw, kw_negacja, num, num_any, has_num

_T: list[Task] = []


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
                       ("rozw2: więcej kontekstu/streaming", ["zwiększ", "zwieksz", "ctx", "n_ctx", "streaming", "krótsz", "krotsz"])]),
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
         expect="KV cache przechowuje klucze i wartości z poprzednich tokenów, żeby nie liczyć ich ponownie. "
                "Prefill przetwarza cały prompt równolegle (duży batch, ograniczony pamięcią), decode generuje "
                "token po tokenie i jest ograniczony przepustowością pamięci. Flash attention przyspiesza obie "
                "fazy, a -b/-ub zwiększają batch przy prefills, co podnosi prefill tok/s kosztem RAM."),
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
         prompt=("Chcesz, by model zawsze zwracał poprawny JSON. Podaj 3 techniki (jedna na linię), począwszy "
                 "od tych najmocniejszych (ograniczających generację)."),
         max_tokens=700,
         evaluator=kw([("grammar/schema", ["grammar", "gramat", "json_schema", "gfn", "constrained", "logit", "ograniczen"]),
                       ("format w promptcie", ["schemat", "schema", "przykład", "przyklad", "instrukcj", "few-shot"]),
                       ("retry/walidacja", ["walidac", "retry", "ponów", "ponow", "json.loads", "sprawdz"])]),
         expect="Najmocniejsze: constrained decoding (grammar/JSON schema w llama.cpp, response_format schema). "
                "Dalej: ścisły schemat + przykład w promptcie. Na końcu: walidacja parsowaniem i retry."),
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
         prompt=("Masz CPU i 16 GB RAM. Co da lepsze wyniki w praktyce: 3B Q8 czy 7B Q4? Odpowiedz jednoznacznie "
                 "i uzasadnij w 2-3 zdaniach, odwołując się do jakości i prędkości."),
         max_tokens=400,
         evaluator=kw([("wybór", ["7b", "7 b", "większ", "wieksz", "q4"]),
                       ("jakość", ["jakoś", "jakos", "rozum", "wied", "zdoln"]),
                       ("prędkość/RAM", ["wolniejsz", "szybsz", "ram", "pamięc", "pamiec", "tok/s"])]),
         expect="Zwykle 7B Q4 bije 3B Q8: parametry dają większe zdolności niż precyzja, a Q4 dla 7B mieści się "
                "w ~4 GB. 3B Q8 jest szybszy, ale słabszy merytorycznie — wybór zależy od budżetu czasu, "
                "ale domyślnie 7B Q4 daje lepszą jakość."),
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
         prompt=("Czym różni się licencja Apache 2.0 od Llama Community License w praktyce wdrożenia komercyjnego? "
                 "Podaj dwie konkretne różnice i jedno ograniczenie Llamy."),
         max_tokens=800,
         evaluator=kw([("apache permisywna", ["permisywn", "swobodn", "bez ogranicze", "komercyjn", "patent"]),
                       ("llama klauzula", ["klauzul", "100 mln", "100m", "miesięczn", "miesieczn", "umow", "umowa z meta", "700 mln"]),
                       ("ograniczenie", ["użytkownik", "uzytkownik", "zakaz", "nie wolno", "marketing", "nazw"])]),
         expect="Apache 2.0 jest permisywna: użycie komercyjne bez dodatkowych warunków + grant patentowy. "
                "Llama Community License ma klauzulę progową (jeśli produkt ma >700 mln aktywnych użytkowników "
                "miesięcznie, potrzebna osobna licencja od Meta) oraz wymóg oznaczania „Built with Llama” "
                "i ograniczenia co do używania nazwy. Przy małych wdrożeniach obie są w praktyce komercyjnie OK."),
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
