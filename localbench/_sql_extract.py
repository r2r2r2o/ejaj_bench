"""Ekstrakcja zapytań SQL z odpowiedzi modelu."""
import re


def extract_sql(text: str) -> str:
    blocks = re.findall(r"```sql\s*(.*?)```", text or "", flags=re.S | re.I)
    if blocks:
        return blocks[0].strip()
    blocks = re.findall(r"```\s*(.*?)```", text or "", flags=re.S)
    for block in blocks:
        # blok kodu innego języka może zawierać "select" w napisie — nie bierzemy go za SQL
        if re.search(r"\b(select|with)\b", block, re.I) and not re.search(
                r"\b(def |import |class |fun |public |static |print\()", block):
            return block.strip()
    # Bez ogrodzenia: zapytanie może zaczynać się od CTE (`WITH ... AS (...)`).
    # Wcześniej cięliśmy od pierwszego `select`, co dla `WITH` zostawiało sierotę
    # `) SELECT ...` i sqlite zgłaszał `near ")": syntax error` na poprawnym wzorcu.
    body = text or ""
    m = re.search(r"\bwith\b.*", body, flags=re.I | re.S)
    if m and re.search(r"\bselect\b", m.group(0), flags=re.I):
        return m.group(0).strip()
    m = re.search(r"\bselect\b.*", body, flags=re.I | re.S)
    return m.group(0).strip() if m else ""


