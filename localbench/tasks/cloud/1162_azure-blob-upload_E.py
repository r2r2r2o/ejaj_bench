# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=azure-blob-upload
# verifier_kind=consistency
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""azure-blob-upload — Azure: wysłanie pliku do Blob Storage

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

STATIC = ["statyczna"]

def _azure_upload_eval() -> "callable":
    """Bramka dla `azure-blob-upload`: polecenie musi BYĆ poleceniem Azure CLI.

    Zmierzone: grupy oparte o podciągi przechodziły odpowiedź, która podaje
    `az storage blob-upload` (myślnik — taka komenda nie istnieje, poprawna ma
    spację), a do tego używa `--source` i `--destination`, których to polecenie
    nie ma. Taka odpowiedź dostawała 0,67, czyli DOKŁADNIE próg zaliczenia.

    Podciągi tego nie odróżnią, bo `az storage blob upload` trafia też
    w `blob-upload`. Dlatego parsujemy pierwszą linię polecenia: bierzemy stertę
    flag `--x` i wykrywamy znane błędne flagi; nie rozstrzygamy poprawności pozostałych.
    """
    import re as _re

    from localbench.static_eval import _norm

    # Odmowa tylko dla znanych niepoprawnych opcji: lista wszystkich opcji
    # CLI zmienia się między wersjami i nie jest wiarygodną białą listą.
    BLEDNE = {"--source", "--destination", "--blob", "--account", "--key",
              "--local-path", "--path", "--file-path", "--dest"}

    def _ewaluacja(text: str, _r: str = "") -> tuple[float, str]:  # `_r` = referencja, nieużywana
        surowy = (text or "").lower()
        tresc = _norm(surowy)
        if any(w in tresc for w in ("nie wiem", "nie mam pewnosci", "trudno powiedziec")):
            return 0.0, "odpowiedz deklaruje brak odpowiedzi"

        # 1) czasownik: `az storage blob upload` (spacja), NIE `blob-upload`
        if _re.search(r"az\s+storage\s+blob\s+upload\b", surowy):
            polecenie_ok = True
            przyczyna = ""
        elif "az storage blob-upload" in surowy or "az storage blobupload" in surowy:
            return 0.0, "komenda `az storage blob-upload` nie istnieje (poprawnie: `blob upload`)"
        else:
            polecenie_ok = False
            przyczyna = "brak `az storage blob upload`"

        # 1b) F0076: deklarowane uwierzytelnianie Entra ID BEZ `--auth-mode login`
        # w poleceniu to fałszywy opis mechanizmu — domyślny tryb CLI to `key`,
        # więc samo `az login` danych nie uwierzytelni. Historyczna referencja
        # („poświadczenia z `--connection-string`, `--sas-token` albo po `az login`
        # (uwierzytelnianie Entra ID)”) pada. Wąsko: tylko słowo `entra`, bo gołe
        # „uwierzytelnianie po az login” przechodzi (HEAD-test, przypadek B).
        # Wyjątek: `--account-key` — jedyna różnica merytoryczna wobec odpowiedzi A
        # z HEAD-testu; klucz działa bez `--auth-mode login`.
        if polecenie_ok and "entra" in tresc \
                and not _re.search(r"auth-mode\s+login", surowy) \
                and "--account-key" not in surowy:
            return 0.0, ("opisane uwierzytelnianie Entra ID wymaga `--auth-mode login` "
                         "w poleceniu (domyślnie CLI używa klucza konta)")

        # 2) flagi. Porównujemy NAZWĘ bez `--`, bo odpowiedzi podają też
        # `--container <container-name>` — przy dopasowaniu całego tokenu
        # `--container-name` z metatekstu udawało prawdziwą flagę.
        nazwy = {f.lstrip("-") for f in _re.findall(r"--[a-z][a-z-]*", surowy)}
        # `container` wykluczamy: to akceptowany prefiks `container-name`
        zle = sorted(n for n in nazwy if n in {b.lstrip("-") for b in BLEDNE} - {"container"})
        flagi = {"--" + n for n in nazwy}
        krotkie = set(_re.findall(r"(?<![\w-])-[cnf](?=\s|=|$)", surowy))
        # 3) minimalny zestaw, ktory czyni polecenie wykonywalnym
        # `--container` jest akceptowane przez Azure CLI jako prefiks `--container-name`
        ma_cel = ("--container-name" in flagi) or ("--container" in flagi) or "-c" in krotkie
        ma_nazwe = "--name" in flagi or "-n" in krotkie
        ma_plik = "--file" in flagi or "-f" in krotkie
        ma_konto = "--account-name" in flagi
        ma_poswiadczenie = bool({"--connection-string", "--sas-token", "--account-key"} & flagi) or \
            any(w in tresc for w in ("az login", "entra", "managed identity", "auth-mode login",
                                     "rola", "rbac", "defaultazurecredential"))

        # ŚMIEĆ NIE DOSTAJE PUNKTU. „Brak błędnych flag" to nieosiągnięcie —
        # tekst bez polecenia („qwerty") spełniał ten warunek i zbierał 0,25.
        # Warunki negatywne (brak błędów) mogą tylko ODEJMOWAĆ, nie dodawać.
        if not polecenie_ok:
            return 0.0, przyczyna
        grupy = [polecenie_ok, (ma_cel and ma_nazwe and ma_plik and ma_konto),
                 ma_poswiadczenie, not zle]
        wynik = round(sum(grupy) / len(grupy), 2)
        if wynik < 1.0:
            braki = []
            if not polecenie_ok:
                braki.append(przyczyna)
            if not (ma_cel and ma_nazwe and ma_plik and ma_konto):
                braki.append("brak --container-name/--name/--file/--account-name")
            if not ma_poswiadczenie:
                braki.append("brak sposobu uwierzytelnienia")
            if zle:
                braki.append("flagi, ktorych komenda nie ma: " + ", ".join(zle))
            return wynik, "; ".join(braki)
        return 1.0, "ok"

    _ewaluacja.requires = []
    return _ewaluacja

_T: list[Task] = [
    Task(key="azure-blob-upload", domain="azure", level=2, tags=STATIC,
             title="Azure: wysłanie pliku do Blob Storage",
             # B.2w: PROMPT bez nazwy komendy. Wcześniej stała w pytaniu, więc
             # grupa ["az storage blob upload"] dawała punkt za przepisanie
             # pytania — a odpowiedź z `blob-upload` (myślnik) i flagami
             # --source/--destination, których ta komenda nie ma, dostawała 0,67.
             prompt=("Jak w Azure CLI wysłać plik do kontenera Blob Storage?\n"
                     "Podaj jedno działające polecenie z komendą `az storage blob` "
                     "i wyjaśnij, skąd biorą się poświadczenia."),
             max_tokens=500,
             evaluator=_azure_upload_eval(),
             expect="`az storage blob upload --account-name <konto> --container-name <kontener> "
                    "--name <blob> --file <plik> --auth-mode login` — po `az login` "
                    "uwierzytelnianie danych używa tokenu Entra ID; tożsamość wymaga "
                    "odpowiedniej roli danych, np. Storage Blob Data Contributor.")
]


def fill() -> None:
    register(_T)
