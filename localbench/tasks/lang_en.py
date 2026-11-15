"""English language understanding: grammar, vocabulary, reading comprehension, register."""
from __future__ import annotations

import re

from . import Task, any_group, contains_all, matches, register

_T: list[Task] = []


def fill() -> None:
    register(_T)


EN_SYSTEM = "You are a precise English-language assistant. Answer only what is asked, in English."

_T += [
    Task(
        key="en-grammar-tense", domain="angielski", difficulty=1, lang="en", system=EN_SYSTEM,
        title="Verb tense correction",
        prompt=(
            "Correct the sentence and state the rule in one line.\n"
            "Sentence: `She have went to the store yesterday.`\n"
            "Format: first line = corrected sentence, second line starting with `Rule:` ."
        ),
        max_tokens=200,
        evaluator=any_group([["has gone"], ["present perfect", "past simple", "past tense", "went", "irregular"]]),
        expect="She has gone / She went to the store yesterday.",
    ),
    Task(
        key="en-article-choice", domain="angielski", difficulty=1, lang="en", system=EN_SYSTEM,
        title="Articles a/an/the",
        prompt=(
            "Fill in the blanks with the correct article (or `—` if none is needed):\n"
            "1) I saw ___ elephant. 2) ___ sun rises in the east. 3) She is ___ engineer.\n"
            "Format: `1) ..., 2) ..., 3) ...`."
        ),
        max_tokens=150,
        evaluator=lambda text, _r=(""): _eval_articles(text),
        expect="1) an, 2) The, 3) an",
    ),
    Task(
        key="en-confusable", domain="angielski", difficulty=2, lang="en", system=EN_SYSTEM,
        title="Confusable words",
        prompt=(
            "Choose the correct word: `affect` or `effect`?\n"
            "1) The rain will ___ our plans. 2) The medicine had a strong ___ on him.\n"
            "Format: `1) ..., 2) ...`."
        ),
        max_tokens=200,
        evaluator=matches(r"1\)\s*affect[\s\S]*2\)\s*effect"),
        expect="1) affect, 2) effect",
    ),
    Task(
        key="en-phrasal", domain="angielski", difficulty=2, lang="en", system=EN_SYSTEM,
        title="Phrasal verbs",
        prompt=(
            "Replace the underlined informal phrases with formal single-word equivalents:\n"
            "1) We need to `figure out` the cause. 2) They `put off` the meeting. 3) He `gave up` the project.\n"
            "Format: `1) ..., 2) ..., 3) ...`."
        ),
        max_tokens=200,
        evaluator=any_group([["determine", "identify", "establish"], ["postpon", "delayed", "defer"], ["abandon", "relinquish", "cancel"]]),
        expect="determine / postpone / abandon",
    ),
    Task(
        key="en-reading", domain="angielski", difficulty=2, lang="en", system=EN_SYSTEM,
        title="Reading comprehension (inference)",
        prompt=(
            "Read the paragraph and answer.\n\n"
            "\"The team had shipped the feature on Friday. By Monday morning, support tickets had tripled, "
            "and the on-call engineer found that the new caching layer returned stale data whenever the "
            "cluster failed over. The rollback took eleven minutes.\"\n\n"
            "Question: What was the ROOT CAUSE of the incident? Answer in one short sentence."
        ),
        max_tokens=250,
        evaluator=any_group([["stale", "cache", "cach"]]),
        expect="stale data from the new caching layer during failover",
    ),
    Task(
        key="en-language-detection", domain="angielski", difficulty=2, lang="en", system=EN_SYSTEM,
        title="Identify the semantic difference",
        prompt=(
            "Explain the difference between `fewer` and `less` in one sentence, and give one correct example "
            "for each."
        ),
        max_tokens=250,
        evaluator=lambda text, _r=(""): _eval_fewer_less(text),
        expect="fewer = countable, less = uncountable",
    ),
    Task(
        key="en-cloze", domain="angielski", difficulty=2, lang="en", system=EN_SYSTEM,
        title="Cloze: choose the best word",
        prompt=(
            "Choose the best word for each gap (one option per gap, exact form):\n"
            "\"The proposal was rejected ___ the lack of budget, ___ the team had worked on it for months.\"\n"
            "Options for gap 1: because of / despite / although\n"
            "Options for gap 2: even though / because / so\n"
            "Format: `1) ..., 2) ...`."
        ),
        max_tokens=200,
        evaluator=matches(r"1\)\s*because of[\s\S]*2\)\s*even though"),
        expect="1) because of, 2) even though",
    ),
    Task(
        key="en-register", domain="angielski", difficulty=3, lang="en", system=EN_SYSTEM,
        title="Formal register rewrite",
        prompt=(
            "Rewrite this message as a formal email body (max 35 words, must start with 'Dear'):\n"
            "`hey, ur build is broken again, fix it asap pls, we're blocked`"
        ),
        max_tokens=300,
        evaluator=lambda text, _r=(""): _eval_formal_en(text),
        expect="Dear Team, could you please investigate the failing build? We are blocked and would appreciate a quick fix. Thank you.",
    ),
    Task(
        key="en-idiom", domain="angielski", difficulty=2, lang="en", system=EN_SYSTEM,
        title="Idiom comprehension",
        prompt=(
            "Explain what `to bite the bullet` means in one sentence and use it in a work-related example."
        ),
        max_tokens=250,
        evaluator=any_group([["accept", "face", "endure", "tolerate", "get through"], ["decision", "task", "painful", "unpleasant", "difficult"]]),
        expect="accept something unpleasant; endure a difficult decision",
    ),
    Task(
        key="en-collocations", domain="angielski", difficulty=2, lang="en", system=EN_SYSTEM,
        title="Collocations",
        prompt=(
            "Fill in the missing preposition: 1) depend ___ , 2) consist ___ , 3) good ___ , 4) interested ___ .\n"
            "Format: `1) ..., 2) ..., 3) ..., 4) ...`."
        ),
        max_tokens=200,
        evaluator=matches(r"1\)\s*on[\s\S]*2\)\s*of[\s\S]*3\)\s*at[\s\S]*4\)\s*in"),
        expect="1) on, 2) of, 3) at, 4) in",
    ),
]


def _eval_articles(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    g1 = bool(re.search(r"1\)\s*an\b", body))
    g2 = bool(re.search(r"2\)\s*the\b", body))
    g3 = bool(re.search(r"3\)\s*an\b", body))
    return (g1 + g2 + g3) / 3, f"1={g1}, 2={g2}, 3={g3}"


def _eval_fewer_less(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    countable = any(k in body for k in ("countable", "count noun", "countnouns", "count nouns", "individually"))
    uncountable = any(k in body for k in ("uncountable", "mass noun", "mass nouns", "not countable"))
    example = "fewer" in body and "less" in body
    score = 0.4 * countable + 0.4 * uncountable + 0.2 * example
    return score, f"countable={countable}, uncountable={uncountable}, przykłady={example}"


def _eval_formal_en(text: str) -> tuple[float, str]:
    # Odpowiedź bywa w bloku kodu — ogrodzenie i język nie są częścią listu,
    # a przez nie „Dear" nie stało na początku i formalność wychodziła False.
    body = re.sub(r"```[A-Za-z0-9_+-]*", " ", text or "").replace("`", " ").strip()
    words = re.findall(r"[A-Za-z']+", body)
    n = len(words)
    formal = body.lower().startswith("dear")
    low = " " + body.lower() + " "
    slang = [
        s for s in (" ur ", " ur,", "asap", " pls", "hey", " u ", "gonna", "broken again")
        if s in low
    ]
    polite = any(k in body.lower() for k in ("would", "could", "kindly", "please", "appreciate"))
    if n > 35:
        return 0.0, f"{n} words (limit 35)"
    # Brak slangu nie może dawać punktów sam z siebie: „Sorry, I can't help." nie ma
    # slangu i dostawało 0,3. Wymagamy formalnego otwarcia i uprzejmości.
    score = (0.55 * formal + 0.45 * polite) if not slang else 0.0
    return score, f"{n} words, Dear={formal}, slang={slang or 'none'}, polite={polite}"
