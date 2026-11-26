"""test_0842_polecenie_azure_musi_miec_realne_flagi — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_polecenie_azure_musi_miec_realne_flagi():
    """`azure-blob-upload`: polecenie musi BYĆ poleceniem Azure CLI.

    Wada zmierzona: odpowiedź podająca `az storage blob-upload` (myślnik — taka
    komenda nie istnieje) oraz flagi `--source` i `--destination` (należą do
    `az storage blob upload-batch`, nie do `upload`) dostawała 0,67, czyli
    DOKŁADNIE próg zaliczenia. Grupa `["az storage blob upload"]` trafiała
    w `blob-upload`, bo dopasowanie idzie po podciągu.

    Kryteria zweryfikowane z dokumentacją Microsoftu: `az storage blob upload`
    ma `--account-name`, `--container-name` (skrót `-c`), `--name`, `--file`,
    `--connection-string`, `--sas-token`, `--account-key`, `--auth-mode login`.
    """
    from localbench.quality import _evaluate
    from localbench.tasks import get_tasks

    zad = {t.key: t for t in get_tasks()}["azure-blob-upload"]

    # 1) komenda z myślnikiem zamiast spacji — nie istnieje
    zla = ("```bash\naz storage blob-upload \\\n  --source plik.txt \\\n"
           "  --destination blob \\\n  --account-name konto \\\n  --container kontener\n```\n"
           "Uwierzytelnianie przez --account-name i --key.")
    ocena, det = _evaluate(zad, zla)
    assert ocena < 2 / 3, f"komenda blob-upload dostała {ocena:.2f} ({det})"

    # 2) prawdziwe polecenie, ale wymyślone flagi (--account, --blob)
    flagi_zle = ("az storage blob upload --account konto --container kontener "
                 "--blob blob --file plik.txt\nPoświadczenia pobiera automatycznie.")
    ocena, det = _evaluate(zad, flagi_zle)
    assert ocena < 2 / 3, f"flagi --account/--blob dostały {ocena:.2f} ({det})"

    # 3) poprawne polecenie — pełna nazwa i akceptowany prefiks --container
    for poprawna in (
        "az storage blob upload --account-name konto --container-name kontener "
        "--name blob --file plik.txt\nPoświadczenia: --connection-string, --sas-token, "
        "--account-key albo po `az login` (Entra ID).",
        "az storage blob upload --account-name konto --container kontener "
        "--name blob --file plik.txt  # uwierzytelnianie po az login",
    ):
        ocena, det = _evaluate(zad, poprawna)
        assert ocena == 1.0, f"poprawna odpowiedź dostała {ocena:.2f} ({det})"

    assert _evaluate(zad, zad.solution or zad.expect)[0] == 1.0
    assert _evaluate(zad, zad.prompt)[0] < 2 / 3

