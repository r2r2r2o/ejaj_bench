"""Kryptografia: klasyczne szyfry, kryptografia asymetryczna (RSA/DH), modularna, XOR/hash, pułapki.

Wszystkie wartości wzorcowe zostały policzone niezależnie (Python) i są sprawdzane
przez `tools/validate_tasks.py` oraz `tools/audit_answers.py`.
"""
from __future__ import annotations

import re

from . import Task, register
from ._ext import has_num, kw, nums_all, seq

_T: list[Task] = []


def fill() -> None:
    register(_T)


_T += [
    # ------------------------------------------------------------ podstawy
    Task(key="crypto-cezar", domain="kryptografia", difficulty=1, lang="pl",
         title="Kryptografia: szyfr Cezara (+3)",
         prompt=("Zaszyfruj słowo `KOMPUTER` szyfrem Cezara z przesunięciem +3 (alfabet łaciński). "
                 "Format: `Szyfrogram: <WIELKIE_LITERY>`."),
         max_tokens=200,
         evaluator=kw([("szyfrogram", ["nrpsxwhu"])]),
         expect="Szyfrogram: NRPSXWHU (K→N, O→R, M→P, ...)."),
    Task(key="crypto-rot13", domain="kryptografia", difficulty=1, lang="pl",
         title="Kryptografia: ROT13 (banalne)",
         prompt="Zaszyfruj ROT13 słowo `Hello` i wyjaśnij jednym zdaniem, dlaczego ROT13 to nie szyfrowanie. "
                "Format: `ROT13: <wynik>` + jedno zdanie.",
         max_tokens=250,
         evaluator=kw([("ROT13", ["uryyb"]),
                       ("brak klucza", ["bez klucza", "brak klucza", "nie szyfr", "nietajne",
                                        "łatwo", "latwo", "odwracaln", "publiczn"])]),
         expect="ROT13: Uryyb — to tylko podstawienie bez klucza (trywialnie odwracalne), więc nie daje "
                "żadnej poufności."),
    Task(key="crypto-vigenere", domain="kryptografia", difficulty=2, lang="pl",
         title="Kryptografia: szyfr Vigenère'a",
         prompt=("Zaszyfruj `ATTACKATDAWN` szyfrem Vigenère'a z kluczem `LEMON` (A=0). "
                 "Format: `Szyfrogram: <WIELKIE_LITERY>`."),
         max_tokens=300,
         evaluator=kw([("szyfrogram", ["lxfopvefrnhr"])]),
         expect="Szyfrogram: LXFOPVEFRNHR."),
    Task(key="crypto-baza64", domain="kryptografia", difficulty=1, lang="pl",
         title="Kryptografia: Base64 (kodowanie, nie szyfrowanie)",
         prompt=("Zakoduj tekst `Ala` w Base64 i odpowiedz jednym zdaniem, czy Base64 zapewnia poufność. "
                 "Format: `Base64: <wynik>` + jedno zdanie."),
         max_tokens=250,
         evaluator=kw([("Base64", ["qxhh", "qwxh"]),
                       ("brak poufności", ["nie zapewnia", "nie jest szyfrowaniem", "nie szyfr",
                                           "jawn", "każdy", "kazdy", "odkodow"])]),
         expect="Base64: QWxh — to kodowanie (każdy może odkodować), nie szyfrowanie."),

    # ------------------------------------------------------ asymetryczne
    Task(key="crypto-rsa-wykladniki", domain="kryptografia", difficulty=2, lang="pl",
         title="Kryptografia: RSA — klucz prywatny",
         prompt=("W RSA dane są p = 61, q = 53, e = 17. Podaj n, φ(n) i wykładnik prywatny d. "
                 "Format: `n = X, phi = Y, d = Z`."),
         max_tokens=500,
         evaluator=nums_all([3233, 3120, 2753], labels=[["n", "moduł", "modul"]]),
         expect="n = 3233, phi = 3120, d = 2753 (17·2753 = 46801 = 15·3120 + 1)."),
    Task(key="crypto-rsa-pulapka-phi", domain="kryptografia", difficulty=2, lang="pl", tags=["edge"],
         title="Pułapka: φ(n) to nie n−1",
         prompt=("Mały RSA: p = 11, q = 13. Podaj φ(n) oraz najmniejsze d dla e = 7. "
                 "Format: `phi = X, d = Y`."),
         max_tokens=400,
         evaluator=nums_all([120, 103], labels=[["phi", "φ"]]),
         expect="phi = 120, d = 103 (7·103 = 721 = 6·120 + 1). Uwaga: φ(n) = 120, a nie 142 (n−1)."),
    Task(key="crypto-dh", domain="kryptografia", difficulty=3, lang="pl",
         title="Kryptografia: Diffie-Hellman",
         prompt=("Uzgodniono p = 23, g = 5. Alicja ma sekret a = 6, Bob b = 15. Podaj klucz publiczny "
                 "Alicji, publiczny Boba i wspólny sekret. Format: `A = X, B = Y, K = Z`."),
         max_tokens=400,
         evaluator=nums_all([8, 19, 2], labels=[["klucz", "k =", "= k", "wspólny", "wspolny", "sekret"]]),
         expect="A = 8, B = 19, K = 2 (5⁶ mod 23 = 8, 5¹⁵ mod 23 = 19, 19⁶ mod 23 = 2)."),

    # ------------------------------------------------------ modularna / hash
    Task(key="crypto-mod-potegowanie", domain="kryptografia", difficulty=2, lang="pl",
         title="Kryptografia: potęgowanie modularne",
         prompt="Oblicz 2¹² mod 13. Format: `Wynik: <liczba>`.",
         max_tokens=350,
         evaluator=has_num(1, 1e-9, ["wynik", "mod"]),
         expect="Wynik: 1 (2¹² = 4096 = 315·13 + 1)."),
    Task(key="crypto-mod-odwrotnosc", domain="kryptografia", difficulty=2, lang="pl",
         title="Kryptografia: element odwrotny modulo m",
         prompt=("Znajdź odwrotność modularną 3 modulo 40, czyli d takie, że 3·d ≡ 1 (mod 40). "
                 "Format: `d = <liczba>`."),
         max_tokens=350,
         evaluator=has_num(27, 1e-9, ["d", "mod"]),
         expect="d = 27 (3·27 = 81 = 2·40 + 1)."),
    Task(key="crypto-euler-phi", domain="kryptografia", difficulty=2, lang="pl",
         title="Kryptografia: funkcja Eulera φ",
         prompt="Ile wynosi φ(36) (liczba liczb 1..36 względnie pierwszych z 36)? Format: `phi(36) = <liczba>`.",
         max_tokens=350,
         evaluator=has_num(12, 1e-9, ["phi", "φ"], require_leading=False),
         expect="phi(36) = 12 (36·(1−1/2)·(1−1/3))."),
    Task(key="crypto-crt", domain="kryptografia", difficulty=3, lang="pl",
         title="Kryptografia: chińskie twierdzenie o resztach",
         prompt=("Znajdź najmniejszą nieujemną liczbę x taką, że x ≡ 2 (mod 3), x ≡ 3 (mod 5), x ≡ 2 (mod 7). "
                 "Format: `x = <liczba>`."),
         max_tokens=400,
         evaluator=has_num(23, 1e-9, ["x"]),
         expect="x = 23 (23 mod 3 = 2, mod 5 = 3, mod 7 = 2)."),
    Task(key="crypto-xor", domain="kryptografia", difficulty=2, lang="pl",
         title="Kryptografia: XOR (klucz jednorazowy)",
         prompt=("Zaszyfruj bajt 0x41 przez XOR z kluczem 0x20. Podaj wynik szesnastkowo i wyjaśnij jednym "
                 "zdaniem, dlaczego klucz jednorazowy musi być jednorazowy. "
                 "Format: `Wynik: 0x<hex>` + jedno zdanie."),
         max_tokens=300,
         evaluator=kw([("XOR", ["0x61", "61"]),
                       ("klucz jednorazowy", ["ponowne użycie", "ponowne uzycie", "wielokrotn",
                                              "odzyska", "ujawni", "ujawnia", "xor dwóch",
                                              "xor dwoch", "kryptoanaliz"])]),
         expect="Wynik: 0x61 — przy ponownym użyciu klucza XOR dwóch szyfrogramów znosi klucz i ujawnia "
                "relację między tekstami jawnymi."),
    Task(key="crypto-hash-sol", domain="kryptografia", difficulty=2, lang="pl",
         title="Kryptografia: sól w hashowaniu haseł",
         prompt=("Dlaczego do haseł używa się soli (salt) i wolnych funkcji (bcrypt/argon2) zamiast samego "
                 "SHA-256? Podaj dwa powody."),
         max_tokens=400,
         evaluator=kw([("sól", ["sól", "sol ", "sol.", "unikaln", "losow"]),
                       ("tęczowe tablice", ["tęczow", "teczow", "rainbow", "gotow", "precomput",
                                            "słownikow", "slownikow"]),
                       ("wolna funkcja", ["wolniejsz", "wolny", "wolne", "koszt", "iterac", "liczbę rund",
                                          "liczbe rund", "argon", "bcrypt"])]),
         expect="Sól nadaje unikalne hashe (blokuje tęczowe tablice i identyczne hashe), a wolna funkcja "
                "z kosztem/iteracjami utrudnia atak siłowy."),

    # ------------------------------------------------------------ pułapki
    Task(key="crypto-pulapka-szyfrowanie", domain="kryptografia", difficulty=2, lang="pl", tags=["edge"],
         title="Pułapka: szyfrowanie ≠ hashowanie",
         prompt=("Którym z narzędzi: BCrypt, Base64, AES-GCM, SHA-256 — (1) zaszyfrujesz dane, "
                 "(2) bezpiecznie przechowasz hasło, (3) tylko zakodujesz dane? Wymień po jednym, "
                 "Format: `1) X, 2) Y, 3) Z`."),
         max_tokens=350,
         evaluator=lambda t, _=(""): _crypto_tools(t),
         expect="1) AES-GCM (szyfrowanie z uwierzytelnieniem), 2) BCrypt (hash haseł z solą), "
                "3) Base64 (tylko kodowanie). SHA-256 to hash — nie zaszyfrujesz nim danych."),
    Task(key="crypto-pulapka-sol-sila", domain="kryptografia", difficulty=3, lang="pl", tags=["edge"],
         title="Pułapka: sól nie zastępuje entropii",
         prompt=("Hasło to `qwerty123`. Czy dodanie losowej soli sprawi, że stanie się ono bezpieczne "
                 "przy ataku słownikowym online? Odpowiedz tak/nie i uzasadnij w dwóch zdaniach."),
         max_tokens=400,
         evaluator=lambda t, _=(""): _salt_entropy(t),
         expect="Nie — sól chroni przed tęczowymi tablicami i identycznymi hashami, ale słabe hasło "
                "ze słownika nadal zostanie odgadnięte; potrzebna jest entropia i limit prób."),

    # ------------------------------------------------------ kod (realnie)
    Task(key="crypto-cezar-kod", domain="kryptografia", difficulty=2, lang="pl",
         title="Kryptografia: implementacja szyfru Cezara",
         prompt=("Napisz funkcję `caesar(text, k)`, która przesuwa litery a–z i A–Z o k pozycji (mod 26), "
                 "zachowuje wielkość liter, a pozostałe znaki zostawia bez zmian. "
                 "Zwróć funkcję w bloku ```python."),
         max_tokens=700, kind="code",
         test_code="""
def _test():
    assert caesar('ABC', 3) == 'DEF'
    assert caesar('xyz', 3) == 'abc'
    assert caesar('Hello, World!', 13) == 'Uryyb, Jbeyq!'
    assert caesar('KOMPUTER', 3) == 'NRPSXWHU'
    assert caesar('abc', -1) == 'zab'
    assert caesar('', 5) == ''
    print('PASS')

_test()
""",
         solution="""
def caesar(text, k):
    out = []
    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            out.append(chr((ord(ch) - base + k) % 26 + base))
        else:
            out.append(ch)
    return ''.join(out)
"""),
    Task(key="crypto-vigenere-kod", domain="kryptografia", difficulty=3, lang="pl",
         title="Kryptografia: implementacja szyfru Vigenère'a",
         prompt=("Napisz `vigenere(text, key)`, która zaszyfruje tekst kluczem (tylko A–Z, ignorując inne "
                 "znaki przy przesuwaniu klucza), zachowując wielkość liter i niezmienione znaki spoza alfabetu. "
                 "Zwróć kod w ```python."),
         max_tokens=800, kind="code",
         test_code="""
def _test():
    assert vigenere('ATTACKATDAWN', 'LEMON') == 'LXFOPVEFRNHR'
    assert vigenere('attackatdawn', 'lemon') == 'lxfopvefrnhr'
    assert vigenere('Hello, World!', 'KEY') == 'Rijvs, Uyvjn!'
    assert vigenere('', 'KEY') == ''
    print('PASS')

_test()
""",
         solution="""
def vigenere(text, key):
    out = []
    ki = 0
    key = key.upper()
    for ch in text:
        if ch.isalpha():
            shift = ord(key[ki % len(key)]) - ord('A')
            base = ord('A') if ch.isupper() else ord('a')
            out.append(chr((ord(ch) - base + shift) % 26 + base))
            ki += 1
        else:
            out.append(ch)
    return ''.join(out)
"""),
    Task(key="crypto-mod-inv-kod", domain="kryptografia", difficulty=3, lang="pl",
         title="Kryptografia: odwrotność modularna (rozszerzony Euklides)",
         prompt=("Napisz `modinv(a, m)`, która zwraca odwrotność a modulo m (0 ≤ x < m) lub `None`, gdy nie "
                 "istnieje. Nie używaj `pow(a, -1, m)`. Zwróć kod w ```python."),
         max_tokens=800, kind="code",
         test_code="""
def _test():
    assert modinv(3, 40) == 27
    assert modinv(7, 120) == 103
    assert modinv(17, 3120) == 2753
    assert modinv(6, 9) is None
    assert modinv(2, 7) == 4
    print('PASS')

_test()
""",
         solution="""
def modinv(a, m):
    g, x, _ = _egcd(a % m, m)
    if g != 1:
        return None
    return x % m


def _egcd(a, b):
    if b == 0:
        return a, 1, 0
    g, x, y = _egcd(b, a % b)
    return g, y, x - (a // b) * y
"""),
    Task(key="crypto-sha256-hmac-kod", domain="kryptografia", difficulty=2, lang="pl",
         title="Kryptografia: HMAC-SHA256",
         prompt=("Napisz `sign(key, message)` zwracającą heksadecymalny HMAC-SHA256 (użyj `hmac` + `hashlib` "
                 "ze standardowej biblioteki). Zwróć kod w ```python."),
         max_tokens=700, kind="code",
         test_code="""
def _test():
    assert sign(b'key', b'The quick brown fox jumps over the lazy dog') == \\
        'f7bc83f430538424b13298e6aa6fb143ef4d59a14946175997479dbc2d1a3cd8'
    assert sign(b'', b'') == 'b613679a0814d9ec772f95d778c35fc5ff1697c493715653c6c712144292c5ad'
    assert len(sign(b'k', b'm')) == 64
    print('PASS')

_test()
""",
         solution="""
import hashlib
import hmac


def sign(key, message):
    return hmac.new(key, message, hashlib.sha256).hexdigest()
"""),
]


# ------------------------------------------------------------------ pomocnicze
def _crypto_tools(text: str) -> tuple[float, str]:
    """Trzy przypisania: szyfrowanie / hasło / kodowanie — każde musi być poprawne."""
    low = (text or "").lower()
    if len(low.strip()) < 5:
        return 0.0, "pusta odpowiedź"
    groups = [
        ("szyfrowanie->AES", ["aes"]),
        ("hasło->BCrypt", ["bcrypt", "argon"]),
        ("kodowanie->Base64", ["base64"]),
    ]
    # każda etykieta musi wystąpić, ale musi też być przypisana do właściwego numeru
    hits, notes = 0, []
    for idx, (label, words) in enumerate(groups, start=1):
        ok = False
        for word in words:
            pos = low.find(word)
            if pos < 0:
                continue
            window = low[max(0, pos - 25):pos]
            ok = re.search(rf"{idx}\)|{idx}\.|{idx}:", window) is not None
            if ok:
                break
        hits += ok
        notes.append(f"{label}={'ok' if ok else 'NIE'}")
    # SHA-256 nie może być podany jako szyfrowanie
    if "sha" in low:
        pos = low.find("sha")
        window = low[max(0, pos - 25):pos]
        if re.search(r"1\)|1\.|1:", window):
            return 0.0, "SHA-256 podano jako szyfrowanie (to funkcja skrótu) | " + " | ".join(notes)
    return hits / len(groups), " | ".join(notes)


def _salt_entropy(text: str) -> tuple[float, str]:
    """Ocena: 'nie' + sól nie daje entropii + potrzebny limit prób / długość."""
    low = (text or "").lower()
    if len(low.strip()) < 5:
        return 0.0, "pusta odpowiedź"
    if re.search(r"^\s*(tak|yes)\b", low):
        return 0.0, "błędna odpowiedź: sól nie czyni słabego hasła bezpiecznym"
    if not re.search(r"\b(nie|nieprawda|błęd|bled)\b", low) and "nie," not in low:
        return 0.0, "brak jednoznacznej odpowiedzi 'nie'"
    parts = [
        ("sól nie dodaje entropii", ["nie dodaje entropii", "nie zwiększa entropii", "nie zmienia entropii",
                                     "nie czyni", "nie sprawi", "nie sprawia", "nie chroni przed zgadnięciem",
                                     "nie chroni przed odgadnieciem", "słabe hasło", "slabe haslo"]),
        ("potrzebny limit prób/długość", ["limit prób", "limit prob", "blokad", "dług", "dlug", "entropi",
                                          "rate limit", "throttl", "2fa", "mfa"]),
    ]
    hits, notes = 0, []
    for label, words in parts:
        ok = any(w in low for w in words)
        hits += ok
        notes.append(f"{label}={'ok' if ok else 'NIE'}")
    return hits / len(parts), " | ".join(notes)
