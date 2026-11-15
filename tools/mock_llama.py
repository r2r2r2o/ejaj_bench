#!/usr/bin/env python3
"""Mock llama-server: udaje model o zadanej "umiejetnosci" i szybkosci.

Po co: mozna przetestowac harness end-to-end bez pobierania GGUF-ow.
Zwraca poprawne odpowiedzi na zadania z odpowiednim prawdopodobienstwem (deterministycznie
per model + zadanie) i wykonuje skryptowa "naprawe" repozytoriow mini-SWE.

Uzycie:
    python3 tools/mock_llama.py --port 18080 --name mock-a --skill 0.85 --decode-tps 120
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

# ---------------------------------------------------------------- odpowiedzi
GOOD = {
    "stolicę Francji": "Stolica: Paryż",
    "ile metrów ma kilometr": "1) 1000, 2) 3600, 3) 1000",
    "Ile to 17 + 26?": "Wynik: 43",
    "Ile to 12 × 12?": "Wynik: 144",
    "Ile to 15% z 200?": "Wynik: 30",
    "Koło o promieniu 3": "Pole: 28,26",
    "Średnia z liczb 2, 4, 6, 8": "Średnia: 5",
    "Ile to 3/4 + 1/8?": "Wynik: 7/8",
    "Cena po podwyżce o 20%": "Cena: 80 zł",
    "suma liczb od 1 do 100": "Suma: 5050",
    "Rzucamy dwiema kostkami. Jakie jest prawdopodobieństwo, że suma oczek wyniesie 7": "P = 1/6 ≈ 16,7%",
    "Trójkąt ma boki 13, 14, 15": "Pole: 84",
    "Lokata 10 000 zł na 5%": "Kwota: 11576 zł",
    "Samochód jadący 20 m/s hamuje": "Droga: 40 m",
    "Ciało spada swobodnie z 45 m": "t = 3 s",
    "Ciało o masie 2 kg porusza się z prędkością 10 m/s": "Ek = 100 J",
    "Rzucamy 4 razy monetą": "P = 1/4",
    "Zbiór: 3, 7, 7, 19": "średnia: 9, mediana: 7, dominanta: 7",
    "Wszystkie koty mają ogony": "Tak — Filemon jest kotem, a wszystkie koty mają ogony.",
    "Napisz wyrażenie regularne dopasowujące **poprawnie sformatowany** PESEL": "```regex\n^\\d{11}$\n```",
    "Napisz regex dopasowujący wyłącznie ciąg cyfr": "```regex\n^\\d+$\n```",
    "Co dopasowuje `.` w regexie": "`.` dopasowuje dowolny znak poza nową linią; literalną kropkę zapisujemy `\\.`.",
    "Napisz funkcję `second_max(xs)`": "```python\ndef second_max(xs):\n    m1 = m2 = None\n    for x in xs:\n        if m1 is None or x > m1:\n            m1, m2 = x, m1\n        elif x != m1 and (m2 is None or x > m2):\n            m2 = x\n    return m2\n```",
    "Napisz funkcję `avg(nums)`": "```python\ndef avg(nums):\n    if not nums:\n        return None\n    return sum(nums) / len(nums)\n```",
    "Napisz funkcję `debounce(fn, ms)`": "```js\nexport function debounce(fn, ms) {\n  let t = null;\n  return (...a) => {\n    if (t) clearTimeout(t);\n    t = setTimeout(() => fn(...a), ms);\n  };\n}\n```",
    "Napisz funkcję `groupBy(arr, key)`": "```js\nexport function groupBy(arr, key) {\n  return arr.reduce((acc, el) => {\n    (acc[el[key]] ??= []).push(el);\n    return acc;\n  }, {});\n}\n```",
    "Wypisz polecenia, które utworzą `.gitignore`": "```bash\ncat > .gitignore <<'EOF'\n*.log\nbuild/*\n!build/keep.txt\nEOF\ngit add .gitignore\ngit add -f build/keep.txt\n```",
    "Napisz polecenia: utwórz branch `feature`": "```bash\ngit switch -c feature\nprintf 'x\\n' > f.txt\ngit add f.txt\ngit commit -m 'feat: f'\ngit switch main\ngit merge feature\n```",
    "Ostatni commit ma zły komunikat": "```bash\ngit add b.txt\ngit commit --amend -m 'feat: dodaj b'\n```",
    "Czym jest token w LLM": "Token to fragment tekstu (słowo lub część słowa), np. „programowanie” może być 2-3 tokenami.",
    "Czym jest LLM (large language model)": "Duży model językowy: sieć neuronowa (transformer) z wieloma parametrami, trenowana na przewidywanie kolejnego tokenu w tekście.",
    "Wyjaśnij w 3 zdaniach, czym jest token": "Token to podjednostka tekstu (BPE/subword). Koszt i czas liczone są per token, bo model przetwarza tokeny, nie znaki. Dla angielskiego to około 4 znaki na token.",
    "Czym różni się `a ?? b` od `a || b`": "`??` zwraca prawą stronę tylko gdy lewa to null/undefined. `||` także dla 0, '', false, NaN, więc `0 ?? 5` da 0, a `0 || 5` da 5.",
    "Ile cyfr ma 1000! (silnia)": "Cyfr: 2568",
    "Kąt między wskazówkami zegara o 3:15": "Kąt: 7,5°",
    "Masz 100-metrowy sznurek": "Kawałki: 10, Cięcia: 9",
    "Gdy miałem 6 lat, moja siostra miała połowę": "Siostra: 37 lat",
    "W koszyku jest 5 jabłek": "3 jabłka.",
    "Bociana dziobał szpak": (
        "Odpowiedź: 0 razy. Zmiana dotyczy wyłącznie szyku zdania, a nie ról: to szpak przez cały czas "
        "dziobał bociana, a bocian nigdy nie dziobał szpaka."
    ),
    "Czapka i kurtka kosztują razem 110": "Czapka: 5 zł",
    "Ślimak wspina się po ścianie": "Dni: 8",
    "Ojciec ma 40 lat, syn 10": "Za: 20 lat",
    "zdmuchnęło 3 świece": "Rano: 5 — zostały świece, które zgasły, pozostałe się spaliły.",
    "Dwa pociągi dzieli 100 km": "Mucha: 75 km",
    "Masz 9 monet": "Ważenia: 2",
    "Trzej więźniowie w rzędzie": "A: czarny",
    "W koszyku jest 5 jabłek": "3 jabłka.",
    "Napisz konfigurację Terraform tworzącą bucket S3": (
        "```hcl\nvariable \"bucket_name\" {\n  type    = string\n  default = \"acme-reports-2026\"\n}\n\n"
        "resource \"aws_s3_bucket\" \"reports\" {\n  bucket = var.bucket_name\n}\n\n"
        "resource \"aws_s3_bucket_versioning\" \"reports\" {\n  bucket = aws_s3_bucket.reports.id\n"
        "  versioning_configuration {\n    status = \"Enabled\"\n  }\n}\n\n"
        "resource \"aws_s3_bucket_server_side_encryption_configuration\" \"reports\" {\n"
        "  bucket = aws_s3_bucket.reports.id\n  rule {\n"
        "    apply_server_side_encryption_by_default {\n      sse_algorithm = \"AES256\"\n    }\n  }\n}\n\n"
        "output \"bucket_id\" {\n  value = aws_s3_bucket.reports.id\n}\n```"
    ),
    "Napisz minimalną specyfikację OpenAPI 3.1": (
        "```yaml\nopenapi: 3.1.0\ninfo:\n  title: Tasks API\n  version: 1.0.0\npaths:\n"
        "  /tasks:\n    get:\n      responses:\n        '200': {description: OK}\n"
        "    post:\n      responses:\n        '201': {description: Created}\n"
        "  /tasks/{id}:\n    patch:\n      responses:\n        '200': {description: OK}\n"
        "        '404': {description: Not found}\ncomponents:\n  schemas:\n    Task:\n      type: object\n"
        "      properties:\n        id: {type: integer}\n        title: {type: string}\n"
        "        status: {type: string, enum: [open, done]}\n```"
    ),
    "Które metody HTTP są idempotentne": (
        "GET: tak, POST: nie, PUT: tak, PATCH: tak (zgodnie z semantyką merge), DELETE: tak."
    ),
    "Australia": "Australia: Canberra\nKanada: Ottawa\nBrazylia: Brasília\nIndie: New Delhi",
    "Rok przystąpienia Polski": "2004\n1989\n1969",
    "60% uczniów": "Odpowiedź: 6 uczniów",
    "Ania jest starsza": "Najstarszy: Celina, Najmłodszy: Dominik",
    "Oblicz: 17 * 24": "17 * 24 = 408; 3^3 = 27; 128 / 4 = 32; 408 - 27 + 32 = 413.\nWynik: 413",
    "Pociąg wyjeżdża": "17:35",
    "bezchmurne niebo": "Niebo jest niebieskie",
    "liczbie atomowej 26": '{"pierwiastek": "żelazo", "symbol": "Fe"}',
    "Napisz jedno krótkie zdanie o kotach": "Kot chodzi po dachu.",
    "fizzbuzz(n)": (
        "```python\n"
        "def fizzbuzz(n):\n"
        "    out = []\n"
        "    for i in range(1, n + 1):\n"
        "        if i % 15 == 0:\n"
        "            out.append('FizzBuzz')\n"
        "        elif i % 3 == 0:\n"
        "            out.append('Fizz')\n"
        "        elif i % 5 == 0:\n"
        "            out.append('Buzz')\n"
        "        else:\n"
        "            out.append(str(i))\n"
        "    return out\n```"
    ),
    "stats(nums)": (
        "```python\n"
        "def stats(nums):\n"
        "    if not nums:\n"
        "        return None\n"
        "    return {'min': min(nums), 'max': max(nums), 'mean': round(sum(nums) / len(nums), 2)}\n```"
    ),
    "to_roman(n)": (
        "```python\n"
        "VALUES = [('M', 1000), ('CM', 900), ('D', 500), ('CD', 400), ('C', 100), ('XC', 90),\n"
        "          ('L', 50), ('XL', 40), ('X', 10), ('IX', 9), ('V', 5), ('IV', 4), ('I', 1)]\n\n"
        "def to_roman(n):\n"
        "    out = ''\n"
        "    for sym, val in VALUES:\n"
        "        while n >= val:\n"
        "            out += sym\n"
        "            n -= val\n"
        "    return out\n\n"
        "def from_roman(s):\n"
        "    vals = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}\n"
        "    total = 0\n"
        "    for i, ch in enumerate(s):\n"
        "        v = vals[ch]\n"
        "        if i + 1 < len(s) and vals[s[i + 1]] > v:\n"
        "            total -= v\n"
        "        else:\n"
        "            total += v\n"
        "    return total\n```"
    ),
    "Poniższa funkcja ma błąd": (
        "```python\n"
        "def median(values):\n"
        "    values = sorted(values)\n"
        "    n = len(values)\n"
        "    if n == 0:\n"
        "        return None\n"
        "    mid = n // 2\n"
        "    if n % 2 == 1:\n"
        "        return values[mid]\n"
        "    return (values[mid - 1] + values[mid]) / 2\n```"
    ),
    "poszłem do sklepu": "Wczoraj poszedłem do sklepu i kupiłem pięć jabłek.",
    "grochem o ścianę": "Mówić coś bezskutecznie, bez żadnego efektu.",
    # ---------------------------------------------------- etap 7: nowe dziedziny
    "Zaszyfruj słowo `KOMPUTER`": "Szyfrogram: NRPSXWHU",
    "Zaszyfruj `ATTACKATDAWN` szyfrem Vigenère": "Szyfrogram: LXFOPVEFRNHR",
    "W RSA dane są p = 61": "n = 3233, phi = 3120, d = 2753",
    "Uzgodniono p = 23": "A = 8, B = 19, K = 2",
    "Oblicz 2¹² mod 13": "Wynik: 1",
    "Znajdź odwrotność modularną 3 modulo 40": "d = 27",
    "Rzucamy dwiema kostkami. Ile wynosi prawdopodobieństwo, że suma oczek wyniesie 8": "P = 5/36",
    "Losujesz 2 karty z talii 52": "P = 33/221",
    "Choroba występuje u 1% populacji. Test wykrywa ją": "P(choroba|+) = 1/6",
    "Choroba występuje u 1% populacji. Test ma czułość": "≈16,7% (0,0099 / 0,0594)",
    "Dane są wektory a = [1, 2, 3] i b = [4, −1, 2]": "suma: [5, 1, 5], a·b: 8",
    "Oblicz a × b dla a = [1, 2, 3] i b = [4, 5, 6]": "a × b = [−3, 6, −3]",
    "Pomnóż macierze A = [[1, 2], [3, 4]] i B = [[5, 6], [7, 8]]": "A·B = [[19, 22], [43, 50]]",
    "Podaj wyznacznik macierzy [[3, 8], [4, 6]]": "det = −14",
    "Ile maksymalnie porównań wykona wyszukiwanie binarne": "Porównania: 10",
    "Napisz program Logo, który narysuje kwadrat o boku 100": "```logo\nrepeat 4 [ fd 100 rt 90 ]\n```",
    "Napisz program Logo rysujący trójkąt równoboczny": "```logo\nrepeat 3 [ fd 100 rt 120 ]\n```",
    "Napisz program Logo rysujący pięcioramienną gwiazdę": "```logo\nrepeat 5 [ fd 100 rt 144 ]\n```",
    "Napisz program Logo rysujący sześciokąt foremny": "```logo\nrepeat 6 [ fd 50 rt 60 ]\n```",
    "Co narysuje program `repeat 6 [ fd 50 rt 60 ]`": "Figura: sześciokąt foremny, Obwód: 300",
    "Przy `umask 022` jakie uprawnienia": "plik: 644, katalog: 755",
    "Jakie uprawnienia w zapisie literowym daje `chmod 750 plik`": "Uprawnienia: rwxr-x---",
    "Podaj wpis crona uruchamiający `/usr/local/bin/job`": "Wpis: */5 * * * * /usr/local/bin/job",
    "Dla ciągu [10, 9, 2, 5, 3, 7, 101, 18] podaj długość": "Długość: 4",
    "Do pustego kopca minimum wstawiasz kolejno 5, 3, 8, 1": "Kopiec: [1, 3, 8, 5]",
    "strefa czystego transportu": (
        "Od 2027 roku strefa czystego transportu w Białymstoku ograniczy wjazd samochodów spalinowych do centrum."
    ),
}

_GENERIC_OK = "Tak, to poprawne rozwiązanie."
WRONG = "Nie potrafię tego rozwiązać."
WRONG_CODE = "```python\ndef fizzbuzz(n):\n    return []  # TODO\n```"

# ------------------------------------------------------------ naprawy mini-SWE
FIXES = {
    "slugify": (
        "import re\nimport unicodedata\n\n\n"
        "def slugify(text):\n"
        "    if not text:\n"
        "        return ''\n"
        "    text = unicodedata.normalize('NFKD', text)\n"
        "    text = text.replace('ł', 'l').replace('Ł', 'L')\n"
        "    text = text.encode('ascii', 'ignore').decode('ascii')\n"
        "    text = re.sub(r'[^a-zA-Z0-9]+', '-', text.lower())\n"
        "    return text.strip('-')\n"
    ),
    "vaultkit": (
        "import re\n\n"
        "SPECIAL = set('!@#$%^&*()_+-=[]{};:\\'\\\",.<>/?')\n\n\n"
        "def evaluate(password):\n"
        "    problems = []\n"
        "    if len(password) < 12:\n"
        "        problems.append('Za krótka długość hasła (min. 12 znaków)')\n"
        "    if not any(c.isupper() for c in password):\n"
        "        problems.append('Brak wielkiej litery')\n"
        "    if not any(c.islower() for c in password):\n"
        "        problems.append('Brak małej litery')\n"
        "    if not any(c.isdigit() for c in password):\n"
        "        problems.append('Brak cyfry')\n"
        "    if not any(c in SPECIAL for c in password):\n"
        "        problems.append('Brak znaku specjalnego')\n"
        "    if re.search(r'(.)\\1\\1', password):\n"
        "        problems.append('Zawiera powtarzające się znaki pod rząd')\n"
        "    if ' ' in password:\n"
        "        problems.append('Hasło zawiera spację')\n"
        "    if 'password' in password.lower():\n"
        "        problems.append('Hasło zawiera słowo password')\n"
        "    rules = 8\n"
        "    score = round(100 * (rules - len(problems)) / rules) if password else 0\n"
        "    return {'ok': not problems, 'score': score, 'problems': problems}\n"
    ),
    "ledgerlite": (
        "class Account:\n"
        "    def __init__(self, owner):\n"
        "        self.owner = owner\n"
        "        self.balance = 0.0\n"
        "        self.history = []\n\n"
        "    def _check(self, amount):\n"
        "        if amount is None or amount <= 0:\n"
        "            raise ValueError('Kwota musi być dodatnia')\n\n"
        "    def deposit(self, amount):\n"
        "        self._check(amount)\n"
        "        self.balance = round(self.balance + amount, 2)\n"
        "        self.history.append(('deposit', round(amount, 2), self.balance))\n"
        "        return self.balance\n\n"
        "    def withdraw(self, amount):\n"
        "        self._check(amount)\n"
        "        if round(amount, 2) > self.balance:\n"
        "            raise ValueError('Brak wystarczających środków na koncie')\n"
        "        self.balance = round(self.balance - amount, 2)\n"
        "        self.history.append(('withdraw', round(amount, 2), self.balance))\n"
        "        return self.balance\n\n"
        "    def transfer_to(self, other, amount):\n"
        "        self._check(amount)\n"
        "        if round(amount, 2) > self.balance:\n"
        "            raise ValueError('Brak wystarczających środków na koncie')\n"
        "        self.withdraw(amount)\n"
        "        other.deposit(amount)\n"
        "        return self.balance\n"
    ),
}

MAIN_FILE = {"slugify": "shopkit/text.py", "vaultkit": "vaultkit/policy.py", "ledgerlite": "ledgerlite/account.py"}
BROKEN_FIX = "# 'poprawka' bez zmian\n"


# ------------------------------------------------------------------- logika
def _hash(key: str) -> float:
    return int(hashlib.sha256(key.encode()).hexdigest()[:8], 16) / 0xFFFFFFFF


def quality_answer(prompt: str, model: str, skill: float) -> str:
    for needle, answer in GOOD.items():
        if needle in prompt:
            ok = _hash(model + needle) < skill
            if not ok:
                return WRONG_CODE if "```" in answer else WRONG
            return answer
    # zadania spoza slownika: odpowiedz "sensowna" dla czesci zadan, inaczej odmowa
    if "<solution>" in prompt:
        return WRONG
    if _hash(model + prompt[:120]) < skill:
        return _GENERIC_OK
    return WRONG


def swe_action(messages: list[dict], model: str, skill: float) -> str:
    issue = messages[1]["content"] if len(messages) > 1 else ""
    repo = None
    for key in MAIN_FILE:
        if key in issue:
            repo = key
            break
    if repo is None:
        return json.dumps({"action": "finish", "summary": "nie znalazłem zgłoszenia"})
    step = sum(1 for m in messages if m.get("role") == "assistant")
    difficulty = {"slugify": 1.0, "vaultkit": 0.85, "ledgerlite": 0.92}[repo]
    success = _hash(model + repo) < skill * difficulty
    path = MAIN_FILE[repo]
    if success:
        script = [
            {"action": "read_file", "path": path},
            None,  # write_file z poprawną treścią
            {"action": "run", "command": f"python -c \"import {path.split('/')[0]}\""},
            {"action": "finish", "summary": f"naprawiono {path}"},
        ]
        act = script[min(step, len(script) - 1)]
        if act is None:
            return f'```write_file path="{path}"\n{FIXES[repo]}```'
        return f"```action\n{json.dumps(act, ensure_ascii=False)}\n```"
    script = [
        {"action": "read_file", "path": path},
        None,
        {"action": "finish", "summary": "gotowe"},
    ]
    act = script[min(step, len(script) - 1)]
    if act is None:
        return f'```write_file path="{path}"\n{BROKEN_FIX}```'
    return f"```action\n{json.dumps(act, ensure_ascii=False)}\n```"


def make_text(payload: dict, model: str, skill: float) -> str:
    messages = payload.get("messages") or []
    is_agent = bool(messages) and "agentem programistycznym" in (messages[0].get("content") or "")
    if is_agent:
        return swe_action(messages, model, skill)
    prompt = " ".join(m.get("content") or "" for m in messages)
    return quality_answer(prompt, model, skill)


# ------------------------------------------------------------------ serwer
class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    model_name = "mock"
    skill = 0.8
    decode_tps = 120.0
    prefill_tps = 800.0
    delay_scale = 0.3

    def log_message(self, *args):
        return

    def _send_json(self, obj, code=200):
        body = json.dumps(obj, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _json(self, code, data):
        body = json.dumps(data).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/health":
            return self._send_json({"status": "ok"})
        if self.path == "/props":
            return self._send_json(
                {"model_path": f"{self.model_name}.gguf", "n_ctx": 8192, "total_slots": 1,
                 "build_info": "mock-llama-server", "chat_template": "{{messages}}"}
            )
        if self.path == "/v1/models":
            return self._send_json({"data": [{"id": self.model_name}]})
        return self._send_json({"error": "not found"}, 404)

    def do_POST(self):
        if self.path.startswith("/slots"):
            self._json(200, {"status": "erased"})
            return
        length = int(self.headers.get("Content-Length", 0))
        payload = json.loads(self.rfile.read(length) or b"{}")
        messages = payload.get("messages") or [{"role": "user", "content": payload.get("prompt", "")}]
        text = make_text({"messages": messages}, self.model_name, self.skill)

        prompt_chars = sum(len(m.get("content") or "") for m in messages)
        prompt_n = max(1, prompt_chars // 4)
        predicted_n = max(1, len(text) // 4)
        prefill_ms = 1000.0 * prompt_n / self.prefill_tps
        decode_ms = 1000.0 * predicted_n / self.decode_tps
        timings = {
            "prompt_n": prompt_n,
            "predicted_n": predicted_n,
            "prompt_ms": prefill_ms,
            "prompt_per_second": prompt_n / (prefill_ms / 1000.0),
            "predicted_ms": decode_ms,
            "predicted_per_second": predicted_n / (decode_ms / 1000.0),
        }
        # symulacja czasu: najpierw "prefill", potem "dekodowanie"
        time.sleep((prefill_ms + decode_ms) / 1000.0 * self.delay_scale)

        if payload.get("stream"):
            self.send_response(200)
            self.send_header("Content-Type", "text/event-stream")
            self.send_header("Transfer-Encoding", "chunked")
            self.send_header("Connection", "close")
            self.end_headers()
            parts = [text[i : i + 40] for i in range(0, len(text), 40)] or [""]
            for i, part in enumerate(parts):
                chunk = {"choices": [{"delta": {"content": part}}]}
                if i == len(parts) - 1:
                    chunk["choices"][0]["finish_reason"] = "stop"
                    chunk["timings"] = timings
                data = f"data: {json.dumps(chunk, ensure_ascii=False)}\n\n".encode()
                self.wfile.write(f"{len(data):X}\r\n".encode() + data + b"\r\n")
            self.wfile.write(b"0\r\n\r\n")
            self.close_connection = True
            return

        return self._send_json(
            {
                "choices": [{"message": {"role": "assistant", "content": text}, "finish_reason": "stop"}],
                "usage": {"prompt_tokens": prompt_n, "completion_tokens": predicted_n},
                "timings": timings,
            }
        )


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=18080)
    ap.add_argument("--name", default="mock-model")
    ap.add_argument("--skill", type=float, default=0.8, help="0..1 - jak czesto model odpowiada poprawnie")
    ap.add_argument("--decode-tps", type=float, default=120.0)
    ap.add_argument("--prefill-tps", type=float, default=800.0)
    ap.add_argument("--delay-scale", type=float, default=0.3, help="0 = bez symulacji czasu")
    args = ap.parse_args()

    Handler.model_name = args.name
    Handler.skill = args.skill
    Handler.decode_tps = args.decode_tps
    Handler.prefill_tps = args.prefill_tps
    Handler.delay_scale = args.delay_scale

    srv = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    print(f"mock llama-server: {args.name} na http://127.0.0.1:{args.port} "
          f"(skill={args.skill}, decode={args.decode_tps} tok/s)", flush=True)
    srv.serve_forever()


if __name__ == "__main__":
    main()
