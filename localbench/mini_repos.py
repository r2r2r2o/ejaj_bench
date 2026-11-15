"""Trzy male repozytoria do mini-SWE. Kazde ma wady, ktore agent musi naprawic.

Pliki `grade` NIE sa kopiowane do srodowiska agenta - wchodza dopiero na etapie oceny,
do osobnej kopii katalogu, wiec agent nie moze ich podmienic ani przeczytac.
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass
class MiniRepo:
    name: str
    issue: str                      # tresc zadania widziana przez agenta
    files: dict[str, str]           # stan poczatkowy (z bledami)
    grade: dict[str, str]           # ukryte testy (pytest)
    entry_hint: str = ""            # dodatkowa wskazowka dla agenta


SLUGIFY = MiniRepo(
    name="slugify",
    issue=(
        "Biblioteka `shopkit` ma generować slugi URL z tytułów, ale działa źle: "
        "polskie znaki znikają zamiast być transliterowane, interpunkcja nie zamienia się na myślnik, "
        "a wielokrotne spacje dają kilka myślników pod rząd.\n\n"
        "Napraw `slugify()` w `shopkit/text.py`. Oczekiwane zachowanie:\n"
        "- małe litery,\n"
        "- polskie znaki transliterowane do ASCII (ż→z, ó→o, ł→l, ą→a itd.),\n"
        "- każdy znak niealfanumeryczny zamieniany na pojedynczy myślnik,\n"
        "- brak myślników na początku i końcu, pusty string dla pustego wejścia.\n"
        "Przykład: slugify(\"Zażółć gęślą jaźń!\") == \"zazolc-gesla-jazn\"."
    ),
    files={
        "README.md": "# shopkit\n\nPomocnicze funkcje do sklepu. Moduł `shopkit.text` generuje slugi URL.\n",
        "shopkit/__init__.py": "from .text import slugify  # noqa: F401\n__all__ = [\"slugify\"]\n",
        "shopkit/text.py": (
            "import re\n\n\n"
            "def slugify(text):\n"
            '    """Zamienia tekst w slug URL, np. do adresu produktu."""\n'
            "    text = text.lower().strip()\n"
            '    text = re.sub(r\"[^a-z0-9\\- ]\", \"\", text)\n'
            '    text = re.sub(r\"\\s+\", \"-\", text)\n'
            "    return text\n"
        ),
    },
    grade={
        "test_slugify.py": (
            "from shopkit.text import slugify\n\n\n"
            "def test_zwykly_tekst():\n"
            '    assert slugify("Hello, World!") == "hello-world"\n\n\n'
            "def test_polskie_znaki():\n"
            '    assert slugify("Zażółć gęślą jaźń!") == "zazolc-gesla-jazn"\n\n\n'
            "def test_akcenty_zachodnie():\n"
            '    assert slugify("Café déjà vu") == "cafe-deja-vu"\n\n\n'
            "def test_wielokrotne_spacje():\n"
            '    assert slugify("  multiple   spaces  ") == "multiple-spaces"\n\n\n'
            "def test_pusty_string():\n"
            '    assert slugify("") == ""\n\n\n'
            "def test_cyfry_i_interpunkcja():\n"
            '    assert slugify("Wersal 2026!") == "wersal-2026"\n'
        )
    },
    entry_hint="Test poleceń: `python -c \"from shopkit.text import slugify; print(slugify('Zażółć!'))\"`",
)


PASSWORD = MiniRepo(
    name="password-policy",
    issue=(
        "Moduł `vaultkit.policy.evaluate()` ma oceniać siłę hasła, ale jego logika jest niespójna "
        "i nie zgłasza wszystkich problemów.\n\n"
        "Napraw `evaluate(password)` w `vaultkit/policy.py`. Wymagania:\n"
        "- zwraca dict z kluczami: `ok` (bool), `score` (int 0-100), `problems` (lista stringów po polsku),\n"
        "- 8 reguł: długość ≥ 12, wielka litera, mała litera, cyfra, znak specjalny z zestawu "
        "!@#$%^&*()_+-=[]{};:'\",.<>/? , brak trzech identycznych znaków pod rząd, brak spacji, "
        "brak słowa \"password\" (bez względu na wielkość liter),\n"
        "- `score` = 100 * liczba spełnionych reguł / 8 (zaokrąglone do liczby całkowitej),\n"
        "- `ok` = True tylko gdy spełnione są wszystkie reguły,\n"
        "- każdy niespełniony warunek dodaje jeden komunikat do `problems`. Komunikaty muszą zawierać "
        "rdzenie słów (w dowolnej odmianie, wielkość liter nie ma znaczenia): `długoś`, `wielka litera`, "
        "`mała litera`, `cyfr`, `specjaln`, `powtarzając`, `spacj`, `password`,\n"
        "- kolejność komunikatów: zgodna z listą reguł powyżej.\n"
        "Hasło puste: score == 0, ok == False."
    ),
    files={
        "README.md": "# vaultkit\n\nWalidacja haseł dla panelu klienta.\n",
        "vaultkit/__init__.py": "from .policy import evaluate  # noqa: F401\n__all__ = [\"evaluate\"]\n",
        "vaultkit/policy.py": (
            "SPECIAL = set(\"!@#$%^&*()_+-=[]{};:'\\\",.<>/?\")\n\n\n"
            "def evaluate(password):\n"
            '    """Zwraca ocenę siły hasła: dict(ok, score, problems)."""\n'
            "    problems = []\n"
            "    if len(password) < 8:\n"
            "        problems.append('Za krótka długość hasła')\n"
            "    if not any(c.isupper() for c in password):\n"
            "        problems.append('Brak wielkiej litery')\n"
            "    if not any(c.islower() for c in password):\n"
            "        problems.append('Brak małej litery')\n"
            "    if ' ' in password:\n"
            "        problems.append('Hasło zawiera spację')\n"
            "    score = min(100, len(password) * 5)\n"
            "    return {'ok': not problems, 'score': score, 'problems': problems}\n"
        ),
    },
    grade={
        "test_policy.py": (
            "from vaultkit.policy import evaluate\n\n"
            "DOBRE = 'Tajne-Haslo-2026!'\n\n\n"
            "def test_dobre_haslo():\n"
            "    r = evaluate(DOBRE)\n"
            "    assert r['ok'] is True, r\n"
            "    assert r['score'] == 100, r\n"
            "    assert r['problems'] == [], r\n\n\n"
            "def test_za_krotkie():\n"
            "    r = evaluate('Ab1!')\n"
            "    assert r['ok'] is False\n"
            "    assert any('długoś' in p.lower() for p in r['problems']), r\n\n\n"
            "def test_brak_cyfry():\n"
            "    r = evaluate('BezCyfrHaslo!')\n"
            "    assert r['ok'] is False\n"
            "    assert any('cyfr' in p.lower() for p in r['problems']), r\n\n\n"
            "def test_powtorzenia():\n"
            "    r = evaluate('Aaaaaaaaaaaa1!')\n"
            "    assert r['ok'] is False\n"
            "    assert any('powtarzaj' in p.lower() for p in r['problems']), r\n\n\n"
            "def test_slowo_password():\n"
            "    r = evaluate('SuperPassword123!')\n"
            "    assert r['ok'] is False\n"
            "    assert any('password' in p.lower() for p in r['problems']), r\n\n\n"
            "def test_spacja():\n"
            "    r = evaluate('Tajne Haslo 2026!')\n"
            "    assert r['ok'] is False\n"
            "    assert any('spacj' in p.lower() for p in r['problems']), r\n\n\n"
            "def test_brak_znaku_specjalnego():\n"
            "    r = evaluate('TajneHaslo2026')\n"
            "    assert r['ok'] is False\n"
            "    assert any('specjaln' in p.lower() for p in r['problems']), r\n\n\n"
            "def test_puste_haslo():\n"
            "    r = evaluate('')\n"
            "    assert r['score'] == 0 and r['ok'] is False, r\n\n\n"
            "def test_score_posredni():\n"
            "    r = evaluate('Tajnehaslo1')\n"
            "    assert 0 < r['score'] < 100, r\n"
        )
    },
    entry_hint="Test poleceń: `python -c \"from vaultkit.policy import evaluate; print(evaluate('Tajne-Haslo-2026!'))\"`",
)


BANK = MiniRepo(
    name="ledgerlite",
    issue=(
        "Klasa `Account` w `ledgerlite/account.py` obsługuje konto bankowe, ale jest niebezpieczna:\n"
        "pozwala wypłacić więcej niż wynosi saldo, nie zaokrągla kwot do groszy i nie jest odporna "
        "na błędy przy przelewach (saldo potrafi zniknąć).\n\n"
        "Napraw ją, zachowując publiczne API:\n"
        "- `Account(owner)`, atrybut `balance` (float, start 0.0),\n"
        "- `deposit(amount)` - ValueError gdy amount <= 0; zwraca nowe saldo; kwoty zaokrąglane do 2 miejsc,\n"
        "- `withdraw(amount)` - ValueError gdy amount <= 0 lub gdy brak środków (komunikat musi zawierać "
        "słowo \"środków\"); przy błędzie saldo i historia pozostają NIEZMIENIONE,\n"
        "- `history` - lista krotek (typ, kwota, saldo_po), typ to 'deposit' lub 'withdraw',\n"
        "- `transfer_to(inny, amount)` - atomowo: albo obie operacje się udają, albo żadna "
        "(przy niepowodzeniu oba konta wracają do stanu wyjściowego)."
    ),
    files={
        "README.md": "# ledgerlite\n\nMinimalna warstwa kont bankowych (demo).\n",
        "ledgerlite/__init__.py": "from .account import Account  # noqa: F401\n__all__ = [\"Account\"]\n",
        "ledgerlite/account.py": (
            "class Account:\n"
            "    def __init__(self, owner):\n"
            "        self.owner = owner\n"
            "        self.balance = 0.0\n"
            "        self.history = []\n\n"
            "    def deposit(self, amount):\n"
            "        self.balance += amount\n"
            "        self.history.append(('deposit', amount, self.balance))\n"
            "        return self.balance\n\n"
            "    def withdraw(self, amount):\n"
            "        self.history.append(('withdraw', amount, self.balance - amount))\n"
            "        self.balance -= amount\n"
            "        return self.balance\n\n"
            "    def transfer_to(self, other, amount):\n"
            "        self.balance -= amount\n"
            "        self.history.append(('withdraw', amount, self.balance))\n"
            "        other.deposit(amount)\n"
            "        return self.balance\n"
        ),
    },
    grade={
        "test_account.py": (
            "import pytest\n\n"
            "from ledgerlite.account import Account\n\n\n"
            "def test_deposit():\n"
            "    a = Account('Ala')\n"
            "    assert a.deposit(100) == 100.0\n"
            "    assert a.balance == 100.0\n"
            "    assert len(a.history) == 1\n\n\n"
            "def test_deposit_ujemny():\n"
            "    a = Account('Ala')\n"
            "    with pytest.raises(ValueError):\n"
            "        a.deposit(-5)\n"
            "    with pytest.raises(ValueError):\n"
            "        a.deposit(0)\n"
            "    assert a.balance == 0.0 and a.history == []\n\n\n"
            "def test_zaokraglanie():\n"
            "    a = Account('Ala')\n"
            "    a.deposit(0.1)\n"
            "    a.deposit(0.2)\n"
            "    assert abs(a.balance - 0.3) < 1e-12, a.balance\n\n\n"
            "def test_brak_srodkow():\n"
            "    a = Account('Ala')\n"
            "    a.deposit(10)\n"
            "    with pytest.raises(ValueError) as exc:\n"
            "        a.withdraw(50)\n"
            "    assert 'środków' in str(exc.value)\n"
            "    assert a.balance == 10.0\n"
            "    assert len(a.history) == 1\n\n\n"
            "def test_withdraw_ujemny():\n"
            "    a = Account('Ala')\n"
            "    a.deposit(10)\n"
            "    with pytest.raises(ValueError):\n"
            "        a.withdraw(-1)\n"
            "    assert a.balance == 10.0\n\n\n"
            "def test_historia():\n"
            "    a = Account('Ala')\n"
            "    a.deposit(100)\n"
            "    a.withdraw(40)\n"
            "    assert a.history == [('deposit', 100.0, 100.0), ('withdraw', 40.0, 60.0)], a.history\n\n\n"
            "def test_przelew():\n"
            "    a, b = Account('Ala'), Account('Bob')\n"
            "    a.deposit(100)\n"
            "    a.transfer_to(b, 40)\n"
            "    assert a.balance == 60.0 and b.balance == 40.0\n"
            "    assert a.history[-1][0] == 'withdraw' and b.history[-1][0] == 'deposit'\n\n\n"
            "def test_przelew_atomowy():\n"
            "    a, b = Account('Ala'), Account('Bob')\n"
            "    a.deposit(10)\n"
            "    with pytest.raises(ValueError):\n"
            "        a.transfer_to(b, 50)\n"
            "    assert a.balance == 10.0 and b.balance == 0.0\n"
            "    assert len(a.history) == 1 and b.history == []\n"
        )
    },
    entry_hint="Test poleceń: `python -c \"from ledgerlite.account import Account; a=Account('x'); a.deposit(10); print(a.balance)\"`",
)


SUITE: list[MiniRepo] = [SLUGIFY, PASSWORD, BANK]


def get_repos(names: list[str] | None = None) -> list[MiniRepo]:
    if not names:
        return SUITE
    picked = [r for r in SUITE if r.name in names]
    missing = set(names) - {r.name for r in picked}
    if missing:
        raise ValueError(f"Nieznane repo: {sorted(missing)}. Dostepne: {[r.name for r in SUITE]}")
    return picked
