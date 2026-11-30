# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=docker-compose-uslugi
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=infra_chmura_devops
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""docker-compose-uslugi — docker compose: dwie usługi i sieć

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re
from localbench.static_eval import must_have

def _compose_artifact(base):
    import re
    import yaml

    def _environment(raw):
        if isinstance(raw, dict):
            return raw
        if isinstance(raw, list):
            return dict(item.split('=', 1) for item in raw if isinstance(item, str) and '=' in item)
        return {}

    def _env_file_paths(raw):
        items = raw if isinstance(raw, list) else [raw]
        return [item.get('path') if isinstance(item, dict) else item for item in items]

    def _volume_matches(raw, declared):
        for item in raw if isinstance(raw, list) else []:
            if isinstance(item, str):
                parts = item.split(':')
                source, target = (parts[0], parts[1]) if len(parts) >= 2 else (None, None)
            elif isinstance(item, dict) and item.get('type') == 'volume':
                source, target = item.get('source'), item.get('target')
            else:
                continue
            if source in declared and target in ('/var/lib/postgresql/data', '/var/lib/postgresql'):
                return True
        return False

    def _app_has_db_host(app, name):
        env = _environment(app.get('environment'))
        for key, value in env.items():
            if value is None:
                continue
            value = str(value)
            if re.search(r'(?:^|_)host$', str(key), re.I) and value.lower() == str(name).lower():
                return True
            if re.search(r'(?i)(?:host[=:]|@)' + re.escape(str(name)) + r'(?=$|[;:/?\s])', value):
                return True
        return False

    def _ev(text, reference=''):
        body = text or ''
        candidates = re.findall(r'```(?:yaml|yml)?\s*\n(.*?)```', body, re.I | re.S)
        lines = body.splitlines()
        for i, line in enumerate(lines):
            if re.match(r'^services:\s*(?:#.*)?$', line):
                end = i + 1
                while end < len(lines):
                    cur = lines[end]
                    if cur.strip() and not cur[0].isspace() and not re.match(r'^(?:volumes|networks|secrets|configs):\s*(?:#.*)?$', cur):
                        break
                    end += 1
                candidates.append('\n'.join(lines[i:end]))
        valid = False
        for candidate in candidates:
            try:
                doc = yaml.safe_load(candidate)
                services = doc.get('services', {}) if isinstance(doc, dict) else {}
                for db_name, db in services.items():
                    if not isinstance(db, dict) or not re.search(r'(?:^|/)postgres(?::|@|$)', str(db.get('image', '')), re.I):
                        continue
                    env = _environment(db.get('environment', {}))
                    env_file = _env_file_paths(db.get('env_file'))
                    password_value = env.get('POSTGRES_PASSWORD')
                    # environment ma pierwszeństwo nad env_file.
                    password = (bool(re.fullmatch(r'\$\{[^}]+\}', password_value))
                                if isinstance(password_value, str) else
                                'POSTGRES_PASSWORD' not in env and '.env' in env_file)
                    declared = doc.get('volumes') or {}
                    named = isinstance(declared, dict) and _volume_matches(db.get('volumes'), declared)
                    for app_name, app in services.items():
                        if app_name == db_name or not isinstance(app, dict):
                            continue
                        dep = app.get('depends_on', {})
                        spec = dep.get(db_name, {}) if isinstance(dep, dict) else {}
                        if (isinstance(spec, dict) and spec.get('condition') == 'service_healthy'
                            and isinstance(db.get('healthcheck'), dict) and db['healthcheck'].get('test')
                            and named and password and _app_has_db_host(app, db_name)):
                            valid = True
            except (yaml.YAMLError, AttributeError, TypeError):
                continue
        score, detail = base(text, reference)
        if not valid:
            return min(score, .5), 'brak rozpoznanego compose z zależnością, healthcheckiem, wolumenem, hasłem i hostem'
        return score, detail
    _ev.requires = base.requires
    return _ev

_T: list[Task] = [
    Task(key="docker-compose-uslugi", domain="docker", kind="text", level=2,
             tags=["statyczna"],
             title="docker compose: dwie usługi i sieć",
             prompt=("Napisz fragment `compose.yaml` z aplikacją i PostgreSQL: aplikacja ma czekać na "
                     "bazę (`depends_on` z healthcheck), dane bazy mają być w wolumenie, a hasło "
                     "brać z pliku `.env`. Wyjaśnij, jak aplikacja znajdzie bazę po nazwie hosta."),
             max_tokens=1150,
             evaluator=_compose_artifact(must_have([
                 ['nazwa serwisu', 'nazwie serwisu', 'nazwą hosta jest', 'nazwa uslugi', 'nazwy usługi'],
                 ['dns', 'rozwiązuje', 'rozwiazuje', 'rozwiązywanie nazw', 'wbudowany dns'],
                 ['service_healthy', 'czeka na zdrowie', 'zdrowie kontenera', 'zależność od stanu'],
                 ['nazwany wolumen', 'named volume', 'zarządzany przez docker', 'zarzadzany przez docker'],
             ])),
             expect="services:\n  app:\n    environment:\n      - ConnectionStrings__db=Host=db;Database=app;Username=app\n    depends_on:\n      db:\n        condition: service_healthy\n  db:\n    image: postgres:16\n    env_file: .env\n    volumes:\n      - pgdata:/var/lib/postgresql/data\n    healthcheck:\n      test: [\"CMD-SHELL\", \"pg_isready -U app\"]\n      interval: 5s\nvolumes:\n  pgdata:\nW sieci compose działa wbudowany DNS: nazwa serwisu `db` jest nazwą hosta — nazwa usługi jest nazwą hosta. `depends_on` z warunkiem service_healthy pilnuje zdrowia kontenera zanim aplikacja ruszy. Dane trzyma nazwany wolumen (named volume). Hasło bierze się z pliku `.env` lub POSTGRES_PASSWORD=${POSTGRES_PASSWORD}.",
             solution="services:\n  app:\n    build: .\n    environment:\n      - ConnectionStrings__db=Host=db;Database=app;Username=app\n"
                      "    depends_on:\n      db:\n        condition: service_healthy\n  db:\n    image: postgres:16\n"
                      "    env_file: .env\n    volumes:\n      - pgdata:/var/lib/postgresql/data\n"
                      "    healthcheck:\n      test: [\"CMD-SHELL\", \"pg_isready -U app\"]\n      interval: 5s\n"
                      "volumes:\n  pgdata:\n\nW sieci compose obowiązuje wbudowany DNS: nazwa serwisu `db` jest nazwą hosta, więc `depends_on` z warunkiem service_healthy pilnuje, żeby baza była gotowa, a dane trzyma nazwany wolumen.")
]


def fill() -> None:
    register(_T)
