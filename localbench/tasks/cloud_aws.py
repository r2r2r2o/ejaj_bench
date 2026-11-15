"""AWS: IAM, S3, CLI, Lambda, VPC, koszty, CloudWatch. Ocena: struktura JSON + wiedza."""
from __future__ import annotations

import json
import re

from . import Task, any_group, matches, register
from ..util import first_json

_T: list[Task] = []


def fill() -> None:
    register(_T)


def _iam_least_privilege() -> callable:
    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        data = first_json(text)
        if not isinstance(data, dict):
            return 0.0, "brak obiektu JSON (polityka IAM)"
        stmts = data.get("Statement")
        if not isinstance(stmts, list) or not stmts:
            return 0.0, "brak listy Statement"
        stmt = stmts[0]
        action = stmt.get("Action")
        action = action if isinstance(action, list) else [action]
        resource = stmt.get("Resource")
        resource = resource if isinstance(resource, list) else [resource]
        checks = {
            "Action nie jest '*'": all(str(a).strip() != "*" for a in action if a),
            "akcja zawiera s3:GetObject": any("s3:getobject" in str(a).lower() for a in action),
            "Resource wskazuje konkretny prefiks/obiekt": all("*" != str(r).strip() for r in resource)
            and any("/" in str(r) for r in resource),
            "Effect = Allow": str(stmt.get("Effect", "")).lower() == "allow",
        }
        score = sum(checks.values()) / len(checks)
        return score, " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())

    return _ev


def _s3_policy() -> callable:
    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        data = first_json(text)
        if not isinstance(data, dict):
            return 0.0, "brak JSON polityki"
        blob = json.dumps(data).lower()
        checks = {
            "Principal": "principal" in blob,
            "Action s3:GetObject": "s3:getobject" in blob,
            "Resource z ARN": "arn:aws:s3" in blob,
            "warunek (Condition)": "condition" in blob,
            "Deny lub ograniczenie": ("deny" in blob) or ("condition" in blob),
        }
        score = sum(checks.values()) / len(checks)
        return score, " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())

    return _ev


_T += [
    Task(
        key="aws-iam-least-privilege", domain="aws", difficulty=2, lang="pl",
        title="IAM: zasada minimalnych uprawnień",
        prompt=(
            "Klient chce politykę IAM pozwalającą TYLKO na odczyt obiektów z bucketu `acme-reports` "
            "(prefiks `public/`). Zwróć politykę JSON (tylko JSON, bez komentarzy)."
        ),
        max_tokens=500, kind="json",
        evaluator=_iam_least_privilege(),
        expect='{"Version":"2012-10-17","Statement":[{"Effect":"Allow","Action":["s3:GetObject"],'
               '"Resource":"arn:aws:s3:::acme-reports/public/*"}]}',
    ),
    Task(
        key="aws-s3-policy-public", domain="aws", difficulty=3, lang="pl",
        title="S3: bezpieczny dostęp publiczny",
        prompt=(
            "Napisz bucket policy JSON, która zezwala anonimowym użytkownikom (Principal '*') tylko na "
            "`s3:GetObject` w prefiksie `public/`, a wszystko inne blokuje. Dodaj Condition ograniczający "
            "do źródła `https://example.com` (Referer). Tylko JSON."
        ),
        max_tokens=1250, kind="json",
        evaluator=_s3_policy(),
        expect='{"Version":"2012-10-17","Statement":[{"Effect":"Allow","Principal":"*",'
               '"Action":"s3:GetObject","Resource":"arn:aws:s3:::bucket/public/*",'
               '"Condition":{"StringLike":{"aws:Referer":"https://example.com/*"}}}]}',
    ),
    Task(
        key="aws-cli-s3", domain="aws", difficulty=1, lang="pl",
        title="AWS CLI: kopiowanie z filtrem",
        prompt=(
            "Napisz jedno polecenie AWS CLI, które wylistuje obiekty z `s3://acme-logs/2026/` starsze niż 30 dni "
            "i zapisze ich nazwy do pliku `stare.txt`. Użyj `--query` i `--output text`."
        ),
        max_tokens=300,
        evaluator=lambda text, _r=(""): _cli_s3(text),
        expect="aws s3api list-objects-v2 --bucket acme-logs --prefix 2026/ --query \"Contents[?LastModified<=`<date>`].Key\" --output text > stare.txt",
    ),
    Task(
        key="aws-cli-cloudwatch", domain="aws", difficulty=3, lang="pl",
        title="AWS CLI: CloudWatch Logs Insights",
        prompt=(
            "Napisz polecenie AWS CLI uruchamiające zapytanie CloudWatch Logs Insights na grupie "
            "`/aws/lambda/api` za ostatnie 15 minut: policz zdarzenia z błędem (`level=ERROR`) i pogrupuj po "
            "funkcji `endpoint`. Polecenie ma zwracać wynik (`--query`/`--output`)."
        ),
        max_tokens=400,
        evaluator=lambda text, _r=(""): _cli_cw(text),
        expect="aws logs start-query --log-group-name /aws/lambda/api --start-time ... --end-time ... --query-string 'fields @timestamp | filter level=\"ERROR\" | stats count(*) by endpoint'",
    ),
    Task(
        key="aws-lambda-memory", domain="aws", difficulty=2, lang="pl",
        title="Lambda: dobór zasobów i timeout",
        prompt=(
            "Funkcja Lambda przetwarza obraz w 2,5 s przy 512 MB. Przy 1024 MB trwa 1,1 s. "
            "Cena za GB-s jest stała. Czy warto podnieść pamięć? Odpowiedz `Tak`/`Nie` i podaj wyliczony "
            "koszt względny (GB-s) w obu wariantach."
        ),
        max_tokens=350,
        evaluator=lambda text, _r=(""): _lambda_cost(text),
        expect="Tak: 0.5*2.5=1.25 GB-s vs 1*1.1=1.1 GB-s (taniej i szybciej)",
    ),
    Task(
        key="aws-lambda-limit", domain="aws", difficulty=2, lang="pl",
        title="Lambda: limit czasu (timeout)",
        prompt=(
            "Funkcja API Gateway -> Lambda ma domyślny timeout 3 s, przetwarza zapytanie w 12 s. "
            "Podaj dwa poprawne rozwiązania architektoniczne (nie 'podnieś timeout') i wskaż to, "
            "które jest właściwe dla synchronicznego API."
        ),
        max_tokens=400,
        evaluator=any_group([["kolejk", "sqs", "eventbridge"], ["asynchroniczn", "webhook", "polling", "paginacj"], ["ses", "nie dotyczy", "nie nadaje", "synchronicz"]]),
        expect="asynchronicznie przez SQS + polling/webhook; synchroniczne API nie powinno trwać 12 s",
    ),
    Task(
        key="aws-vpc-route", domain="aws", difficulty=3, lang="pl",
        title="VPC: dostęp do S3 bez NAT",
        prompt=(
            "Instancje w prywatnej podsieci (bez NAT Gateway) mają uzyskać dostęp do S3. "
            "Podaj nazwę mechanizmu AWS, który to umożliwia, i gdzie się go konfiguruje (2-3 zdania)."
        ),
        max_tokens=350,
        evaluator=any_group([["vpc endpoint", "gateway endpoint", "privatelink", "endpoint"], ["route table", "tablic", "rut"], ["s3"]]),
        expect="VPC Gateway Endpoint dla S3 + wpis w route table podsieci",
    ),
    Task(
        key="aws-iam-role-vs-user", domain="aws", difficulty=2, lang="pl",
        title="IAM: rola czy użytkownik",
        prompt=(
            "Aplikacja uruchomiona na EC2 potrzebuje dostępu do DynamoDB. Czy należy utworzyć użytkownika IAM "
            "z kluczami dostępowymi, czy rolę? Odpowiedz `Rola`/`Użytkownik` i uzasadnij w jednym zdaniu, "
            "odnosząc się do rotacji poświadczeń."
        ),
        max_tokens=300,
        evaluator=lambda text, _r=(""): _iam_role(text),
        expect="Rola IAM (instance profile) — automatyczna rotacja poświadczeń",
    ),
    Task(
        key="aws-cost-s3", domain="aws", difficulty=3, lang="pl",
        title="Koszty: klasa storage S3",
        prompt=(
            "Masz 10 TB danych archiwalnych, dostępnych średnio raz w roku, przechowywanych 5 lat. "
            "Która klasa S3 jest najtańsza i jaki mechanizm trzeba skonfigurować, aby uniknąć opłat za "
            "wczesne usunięcie? Odpowiedz jednym lub dwoma zdaniami."
        ),
        max_tokens=350,
        evaluator=any_group([["glacier deep", "deep archive"], ["lifecycle", "cykl", "polityk"], ["minimaln", "90", "180", "wczesn", "retention"]]),
        expect="S3 Glacier Deep Archive + lifecycle policy świadoma minimalnego okresu przechowywania",
    ),
]


def _cli_s3(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    checks = {
        "aws s3api/s3": "aws s3" in body,
        "bucket acme-logs": "acme-logs" in body,
        "--query": "--query" in body,
        "--output": "--output" in body,
        "filtr daty": "lastmodified" in body or "older" in body or "date" in body,
    }
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())


def _cli_cw(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    checks = {
        "start-query": "start-query" in body or "filter-log-events" in body,
        "log-group": "--log-group-name" in body,
        "query-string": "--query-string" in body or "query-string" in body,
        "filtr ERROR": "error" in body,
        "group by": "stats" in body and ("by endpoint" in body or "by " in body),
    }
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())


def _lambda_cost(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    yes = bool(re.search(r"\btak\b", body[:40]))
    numbers = {n for n in re.findall(r"\d+(?:[.,]\d+)?", body)}
    has_125 = any(abs(float(n.replace(",", ".")) - 1.25) < 0.01 for n in numbers)
    has_11 = any(abs(float(n.replace(",", ".")) - 1.1) < 0.01 for n in numbers)
    score = 0.4 * yes + 0.3 * has_125 + 0.3 * has_11
    return score, f"Tak={yes}, 1.25 GB-s={has_125}, 1.1 GB-s={has_11}"


def _iam_role(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    role = "rol" in body
    rotation = any(k in body for k in ("rotacj", "rotację", "tymczasow", "sts", "instance profile"))
    return (0.6 * role + 0.4 * rotation), f"rola={role}, rotacja/STS={rotation}"
