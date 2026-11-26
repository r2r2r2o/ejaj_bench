"""Prompt scope and independent controls for five ambiguous benchmark tasks."""

import pytest

from localbench.quality import _evaluate
from localbench.scoring import PASS_THRESHOLD
from localbench.tasks import build_user_prompt, get_task


PATCH = 'json-u-diff-patch'
PERMS = 'tool-u-umask-wspoldzielenie'
FORM = 'winforms-h-errorprovider'
LOGIC = 'fil-v-kwant-istnienie'
COMPOSE = 'tool-v-kompozycja-uslug'


def grade(key, answer):
    task = get_task(key)
    assert task is not None
    return _evaluate(task, answer)[0]


@pytest.mark.parametrize(('key', 'required', 'spoilers'), [
    (PATCH, ('json', 'cofn', 'tablic'), ('6902', '7396', '7386', 'merge patch', 'json patch', '`test`')),
    (PERMS, ('linux', 'grup', 'odczyt', 'zapis'), ('setgid', 'umask', 'acl', '2770')),
    (FORM, ('winforms', 'wbudowan', 'usun'), ('errorprovider', 'seterror', 'validating')),
    (LOGIC, ('pegaz istnieje', 'pegaz nie istnieje', 'niepust', 'a:', 'b:'), ('∃', '∀', '¬', 'a: fałsz', 'b: prawda')),
    (COMPOSE, ('docker compose', 'nazw', 'port'), ('getent', 'nslookup', '0.0.0.0', 'localhost', 'wspólna sieć')),
])
def test_effective_prompt_sets_scope_without_revealing_mechanism(key, required, spoilers):
    task = get_task(key)
    assert task is not None and task.solution
    prompt = build_user_prompt(task)
    assert all(token in prompt.casefold() for token in required)
    assert not any(token in prompt.casefold() for token in spoilers)
    assert grade(key, prompt) == 0.0
    assert grade(key, task.solution) == 1.0


def test_json_standards_reference_uses_current_rfc():
    task = get_task(PATCH)
    assert task is not None and task.solution
    assert '7396' in task.solution
    assert 'w całości' in task.solution and 'tablic' in task.solution
    alternative = ('RFC 6902 opisuje uporządkowane operacje; test sprawdza wartość bazową, a indeks '
                   'tablicy zmienia się po wstawieniu, więc inna baza grozi konfliktem. RFC 7396 zastępuje tablice w całości. '
                   'Zastosowanie do właściwej wersji daje nowy dokument; cofnięcie wymaga starych wartości.')
    assert grade(PATCH, alternative) == 1.0
    assert grade(PATCH, alternative.replace('7396', '9999')) < 1.0
    checked_version = alternative.replace(
        'test sprawdza wartość bazową', 'serwer przez If-Match porównuje ETag klienta z bieżącą wersją',
    )
    assert grade(PATCH, checked_version) == 1.0


@pytest.mark.parametrize('access', [
    'Każdy proces tworzący pliki ustawia umask 007; zwykłe pliki tworzone z trybem 0666 otrzymują 0660.',
    'W procesach tworzących pliki zmieniam umask z 022 na 002.',
    'Nadaję domyślne ACL (setfacl -d) z prawami rwx dla grupy i efektywną maską rwx; zwykłe pliki powstają z rw dla grupy.',
])
def test_linux_accepts_two_ways_to_provide_group_write(access):
    setup = 'Katalog należy do grupy projektu, a chmod 2770 ustawia setgid oraz dostęp dla członków grupy. '
    assert grade(PERMS, setup + access) == 1.0
    assert grade(PERMS, setup + 'Proces ma umask 022; nowe pliki nie mają zapisu dla grupy.') < PASS_THRESHOLD
    assert grade(PERMS, setup + 'Uruchamiam chmod g+w na istniejących plikach.') < PASS_THRESHOLD
    assert grade(PERMS, setup + 'Domyślne ACL: d:g:projekt:rwx,d:m::r--.') < PASS_THRESHOLD


def test_winforms_accepts_different_validation_triggers_but_requires_clear():
    for trigger in ('TextChanged', 'kliknięciu Zapisz'):
        right = (f'Po {trigger} sprawdzam wartość. ErrorProvider.SetError(txt, "Błąd") '
                 'wyświetla ikonę przy polu; ErrorProvider.SetError(txt, "") usuwa błąd.')
        assert grade(FORM, right) == 1.0
        assert grade(FORM, right.replace('SetError(txt, "")', 'SetError(txt, "OK")')) < 1.0
    assert grade(FORM, 'Wyświetl komunikat obok pola przez HTML i CSS.') < PASS_THRESHOLD


def test_winforms_accepts_data_bound_errors():
    answer = ('Przypinam DataSource komponentu ErrorProvider do BindingSource. Model przez IDataErrorInfo '
              'zwraca tekst dla danej właściwości, co pokazuje ikonę przy polu. Po poprawieniu danych model '
              'zwraca pusty napis dla tej właściwości i odświeżam powiązanie.')
    assert grade(FORM, answer) == 1.0


@pytest.mark.parametrize('answer', [
    'A: ∃x P(x); F\nB: ¬∃y P(y); P',
    'B: ∀x ¬P(x); prawda\nA: ¬∀x ¬P(x); fałsz',
    r'A: \(\exists z\, P(z)\); 0' '\nB: forall z: not P(z); 1',
])
def test_quantifiers_accept_equivalent_closed_formulas(answer):
    assert grade(LOGIC, answer) == 1.0


@pytest.mark.parametrize('wrong', [
    'A: ∃x P(x); P\nB: ∀x ¬P(x); F',
    'A: ∃x P(y); F\nB: ¬∃x P(x); P',
    'A: ∃x P(x); F\nB: ∃x ¬P(x); P',
    'A: ∃x P(x); F\nB: ∀x ¬P(x); P\nB: ∃x ¬P(x); P',
])
def test_quantifiers_bind_truth_and_meaning_to_the_requested_statements(wrong):
    assert grade(LOGIC, wrong) < PASS_THRESHOLD


@pytest.mark.parametrize(('dns', 'connection'), [
    ('Z klienta uruchom getent hosts backend.', 'Jeśli dostaniesz IP, sprawdź nc -vz backend 8080 i nasłuch serwera.'),
    ('Sprawdź rozwiązywanie nazwy usługi przez nslookup w kontenerze klienta.', 'Potem sprawdź curl na porcie kontenera i adres nasłuchu aplikacji.'),
])
def test_compose_distinguishes_name_resolution_from_service_reachability(dns, connection):
    topology = ('Usługi we wspólnej sieci mogą użyć nazwy usługi przez wewnętrzny DNS. '
                'Compose tworzy domyślną sieć projektu, jeśli nie zmieniono konfiguracji. ')
    answer = topology + dns + ' ' + connection
    assert grade(COMPOSE, answer) == 1.0
    assert grade(COMPOSE, answer + ' Aby DNS działał, trzeba opublikować port na hoście.') < PASS_THRESHOLD
    assert grade(COMPOSE, topology + dns) < 1.0
