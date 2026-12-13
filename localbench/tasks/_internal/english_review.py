"""Ograniczone kontrole F0262; to nie jest ogólny parser języka angielskiego."""
import re

_TENSE_SENTENCE = re.compile(
    r'(?:(?:corrected(?:\s+sentence)?|sentence)\s*:\s*)?["“]?she\s+went\s+to\s+the\s+store\s+yesterday[.!]?["”]?'
)
_TENSE_PAST = re.compile(r'\b(?:past\s+simple|simple\s+past|past\s+tense|preterite)\b')
_TENSE_FINISHED = re.compile(
    r'\b(?:yesterday|finished|completed|ended|concluded|specific|specified|definite|stated)\b'
)
_TENSE_NEGATED = r'(?<!\bnot\s)(?<!\bnever\s)(?<!n\'t\s)(?<!\bno\s)'
_TENSE_CONFLICT = re.compile(
    r'\b(?:do\s+not|don\'t|never|cannot|can\'t)\s+use\s+(?:the\s+)?(?:simple\s+past|past\s+simple)'
    r'|' + _TENSE_NEGATED + r'\b(?:use|uses|requires?|needs?|takes?)\s+(?:the\s+)?present\s+perfect'
    r'|\b(?:happening\s+now|right\s+now|at\s+the\s+moment|ongoing|in\s+progress|present\s+moment)\b'
)


def tense(text, reference=''):
    """Pół punktu za poprawione zdanie w pierwszej linii, pół za regułę w linii `Rule:`."""
    lines = [line.strip() for line in (text or '').strip().splitlines() if line.strip()]
    lines = [line.replace('**', '').replace('__', '').replace('`', '').strip() for line in lines]
    lines = [line for line in lines if line]
    sentence = bool(lines) and len(lines) <= 2 and bool(_TENSE_SENTENCE.fullmatch(lines[0].casefold()))
    rule_lines = [i for i, line in enumerate(lines) if re.match(r'rule\s*:', line, re.I)]
    rule = False
    if len(rule_lines) == 1 and rule_lines[0] == len(lines) - 1 and rule_lines[0] <= 1:
        body = re.sub(r'^rule\s*:\s*', '', lines[rule_lines[0]], flags=re.I).casefold()
        rule = bool(_TENSE_PAST.search(body) and _TENSE_FINISHED.search(body) and not _TENSE_CONFLICT.search(body))
    return (sentence + rule) / 2, f'poprawione zdanie w 1. linii: {sentence}; reguła w linii Rule:: {rule}'


def phrasal(text,reference=''):
    """Wybrane jednowyrazowe odpowiedniki w żądanych numerowanych miejscach."""
    pattern=(r'\s*1\)\s*([a-z]+)\s*[,;]?\s*'
             r'2\)\s*([a-z]+)\s*[,;]?\s*'
             r'3\)\s*([a-z]+)\s*[.!]?\s*')
    match=re.fullmatch(pattern,text or '',re.I)
    if not match: return 0.0,'wymagane trzy numerowane jednowyrazowe odpowiedniki'
    values=[x.lower() for x in match.groups()]
    accepted=({'determine','identify','establish','ascertain','discover'},
              {'postponed','deferred','delayed'},
              {'abandoned','relinquished','discontinued','terminated'})
    checks=[word in allowed for word,allowed in zip(values,accepted)]
    return (1.0 if all(checks) else 0.0),f'powiązane odpowiedzi={checks}'


def numbered_english_words(text: str, count: int) -> tuple[str, ...]:
    """One whole token in each numbered answer, with optional line breaks."""
    fields = [rf'{i}\)[ \t]*([a-z]+|—)' for i in range(1, count + 1)]
    pattern = r'(?:\s*,\s*|[ \t]*\n\s*)'.join(fields)
    match = re.fullmatch(pattern + r'[.!]?', text.strip(), re.I | re.ASCII)
    return tuple(word.lower() for word in match.groups()) if match else ()


_COUNT_CLASS = (
    r'(?:countable(?: nouns?| items?)?|(?:plural )?count nouns?|plural nouns?|discrete (?:items|objects|units)|'
    r'(?:individual )?(?:plural )?(?:things|objects|items) (?:(?:that )?you can count|'
    r'that can be counted))'
)
_MASS_CLASS = (
    r'(?:uncountable(?: nouns?)?|(?:mass|non[- ]?count) nouns?|non[- ]?count|'
    r'(?:(?:a |an )?(?:amounts?|quantit(?:y|ies))(?: (?:(?:that )?you measure|'
    r'measured as a whole))?))'
)
_CLASSES = rf'{_COUNT_CLASS}|{_MASS_CLASS}'
_QUANTIFIER = r'(?P<term>fewer|less)\b'
_RULES = (
    re.compile(rf'\b{_QUANTIFIER}\s+(?:(?:is\s+)?(?:normally\s+)?(?P<neg>not\s+|never\s+)?'
               rf'(?:(?:used\s+|goes\s+|applies\s+)?(?:for|with|before|to)|modifies)\s+(?:the\s+)?)'
               rf'(?P<cls>{_CLASSES})\b'),
    re.compile(rf'\b(?:for|with|before)\s+(?:the\s+)?(?P<cls>{_CLASSES})\b\s*,\s*'
               rf'(?P<neg>(?:do not|don\x27t|never)\s+)?(?:use|choose|write)\s+{_QUANTIFIER}'),
)
_EXAMPLE = re.compile(
    r'(?:\s+(?!(?:and|or|nor|but|while|whereas|although|though|as|than|that|which|'
    r'in|on|at|with|for|from|of|to|because|so|is|are|was|were|not|would|should|can|'
    r'could|might|must|means?|illustrates?|examples?)\b)[a-z]+(?:-[a-z]+)*\b)+'
)
_EXAMPLE_CLASS = r'(?:count(?:able)?|mass|uncountable|non[- ]?count)[- ]nouns?'
_EXAMPLE_LABEL = re.compile(
    rf'\b(?:(?P<before>{_EXAMPLE_CLASS})\s+example|example\s+for\s+(?P<after>{_EXAMPLE_CLASS}))'
    r'\s*(?:is\b\s*:?|:)\s*$'
)
# This is conservative: an unknown noun is not proof of either countability class.
_COUNT_NOUNS = frozenset('''
    apples bags bicycles bikes birds books bottles boxes buses buttons cars cats chairs clips coins cups
    dogs errors files flowers forks houses items jobs keys letters mistakes oranges pages pebbles pencils
    people plates questions requests rocks seats shops spoons students tickets trees units windows words
'''.split())
_MASS_NOUNS = frozenset('''
    advice air bread butter cash clothing coffee dust flour food furniture honey information luggage milk
    money music noise oil paper rain rice salt sand smoke snow software sugar time traffic water work
'''.split())
_RETRACTION = re.compile(
    r'\b(?:preceding|previous|above|just stated|(?:this|that|those) (?:rule|distinction|examples)|'
    r'everything stated above|(?:rule|distinction)\s+(?:i\s+)?just\s+(?:stated|gave|wrote))\b'
    r'[^.!?;]{0,90}?\b(?:is|are|was|were)\s+(?:(?:all|actually|simply|completely)\s+)*'
    r'(?:wrong|incorrect|false|untrue|backwards|reversed)\b'
    r'|\b(?:the\s+)?(?:reverse|opposite)\s+is\s+(?:also\s+)?(?:right|correct|true)\b'
)
_EXAMPLE_DENIAL = re.compile(
    r"\b(?:neither|(?:do not|don't|never)\s+(?:say|write|use|give))\b"
)
_SENTENCE_MARK = re.compile(r'[.!?]')
_QUOTING = str.maketrans('‘’', "''", '`"“”*')


def _countability_text(text):
    body = ' '.join((text or '').lower().translate(_QUOTING).split())
    # Strip quotation marks but preserve contractions such as "don't".
    body = re.sub(r"(?<![a-z])'|'(?![a-z])", '', body)
    return re.sub(r'\b(?:e\.\s*g\.|i\.\s*e\.)', 'for example', body)


def _countability_examples(body, rule_terms, rules):
    examples = set()
    attached = {rule.end(): set() for rule in rules}
    bad = False
    for term in re.finditer(r'\b(?:fewer|less)\b', body):
        if term.start() in rule_terms:
            continue
        example = _EXAMPLE.match(body, term.end())
        if not example:
            continue
        # A prepositional complement ("of coffee") is not the head ("cups").
        head = example[0].split()[-1]
        good_nouns, wrong_nouns = ((_COUNT_NOUNS, _MASS_NOUNS) if term[0] == 'fewer'
                                  else (_MASS_NOUNS, _COUNT_NOUNS))
        prefix = re.split(r'[.!?;()]|\b(?:but|although|whereas)\b', body[:term.start()])[-1]
        if _EXAMPLE_DENIAL.search(prefix):
            # A rejected wrong example is allowed as a contrast, not counted.
            bad |= head not in wrong_nouns
            continue
        if head not in good_nouns:
            bad = True
            continue
        examples.add(term[0])
        label = _EXAMPLE_LABEL.search(prefix)
        if label:
            kind = 'fewer' if (label['before'] or label['after']).startswith('count') else 'less'
            bad |= kind != term[0]
            continue
        owner = next((rule for rule in reversed(rules) if rule.end() <= term.start()), None)
        if owner and not re.search(r'[.!?]|\bexamples?\s*:', body[owner.end():term.start()]):
            attached[owner.end()].add(term[0])

    for index, rule in enumerate(rules):
        local = attached[rule.end()]
        # A combined example list after both rules is also valid.
        combined = index == len(rules) - 1 and local == {'fewer', 'less'}
        if local and local != {rule['term']} and not combined:
            bad = True
    return examples == {'fewer', 'less'}, bad


def fewer_less(text, reference=''):
    """Powiąż obie reguły i przykłady; nie zgaduj klasy nieznanego rzeczownika."""
    body = _countability_text(text)
    rule_terms = set()
    rules = []
    by_sentence = {}
    bad = False
    for pattern in _RULES:
        for rule in pattern.finditer(body):
            kind = 'fewer' if re.fullmatch(_COUNT_CLASS, rule['cls']) else 'less'
            before = body[max(0, rule.start() - 24):rule.start()]
            denied = bool(rule['neg'] or re.search(
                r"\b(?:not|don't|never)\s+(?:to\s+)?(?:use|choose)\s+$", before,
            ))
            term = rule['term']
            rule_terms.add(rule.start('term'))
            end = _SENTENCE_MARK.search(body, rule.end())
            if (end and end[0] == '?') or (term == kind) == denied:
                bad = True
            elif not denied:
                rules.append(rule)
                by_sentence.setdefault(end.start() if end else len(body), set()).add(term)
    rules.sort(key=lambda rule: rule.start())
    if rules and _RETRACTION.search(body, rules[0].end()):
        bad = True
    rule_ok = any(terms == {'fewer', 'less'} for terms in by_sentence.values())
    example_ok, bad_examples = _countability_examples(body, rule_terms, rules)
    bad |= bad_examples
    return (1.0 if rule_ok and example_ok and not bad else 0.0), (
        f'regula={rule_ok} przyklady={example_ok} sprzecznosc_lub_nieznany_przyklad={bad}'
    )


_BUILD_FAILURE = re.compile(
    r'\b(?:broken|failing)\s+build\b|\bbuild\s+(?:failures?|errors?)\b'
    r'|\bbuild\s+(?:(?:has|is|was|keeps?)\s+)?(?:(?:once again|still|again|repeatedly|currently|now)\s+)?'
    r'(?:fail(?:s|ed|ing)?|broken|not\s+working|breaks?|broke)\b'
)
_OWN_BLOCKAGE = re.compile(
    r"\bwe(?:'re|\s+(?:are|remain))\s+(?:still\s+)?blocked\b"
    r"|\bwe\s+(?:cannot|can't|are\s+unable\s+to)\s+(?:proceed|continue|work)\b"
    r'|\b(?:block(?:s|ing)\s+(?:us|our\s+work|further\s+work|progress)|'
    r'prevent(?:s|ing)\s+us\s+from\s+(?:continuing|proceeding|working))\b'
    r'|\bour\s+work\s+(?:is\s+(?:still\s+)?(?:blocked|on hold)|cannot\s+(?:proceed|continue))\b'
    r'|\b(?:halt(?:s|ed|ing)?|put(?:s|ting)?\s+on\s+hold)\s+our\s+work\b'
    r'|\bput(?:s|ting)?\s+our\s+work\s+on\s+hold\b'
)
_URGENCY = (
    r'quick(?:ly)?|soon|urgent(?:ly)?|prompt(?:ly)?|timely|immediate(?:ly)?|without delay|'
    r'as soon as possible|at (?:the |your )?earliest (?:opportunity|convenience)'
)
_URGENT = re.compile(rf'\b(?:{_URGENCY}|prioriti[sz]e|(?:a|top|high) priority)\b')
_BUILD_OBJECT = (
    r'(?:it|this|(?:the |your |our |this )?(?:(?:recurring|broken|failing) )?'
    r'(?:build(?: failure| issue| error| problem)?|issue|problem|failure))'
)
_REPAIR = (
    rf'(?:fix|repair|resolve|restore|investigate|address|look into)\s+{_BUILD_OBJECT}'
    rf'|(?:diagnose|investigate|inspect)(?:\s+{_BUILD_OBJECT})?\s+and\s+'
    rf'(?:fix|repair|resolve|restore)\s+{_BUILD_OBJECT}'
    rf'|investigate(?=$|\s+(?:{_URGENCY})\b)'
    rf'|get\s+{_BUILD_OBJECT}\s+(?:back up|(?:up and )?running(?: again)?)'
    r'|prioriti[sz]e\s+(?:a |the )?(?:fix|repair|resolution)'
    r'|give\s+(?:this|it|(?:its|the) (?:repair|fix|resolution))\s+(?:top|high) priority'
)
_REPAIR_NOUN = (
    rf'(?:an? |the )?(?:(?:{_URGENCY})\s+)?(?:fix|repair|resolution)\b'
    rf'(?:\s+(?:of|for|to)\s+{_BUILD_OBJECT}\b|(?!\s+(?:of|for|to)\b))'
)
_DIRECT_REPAIR = re.compile(
    rf'\b(?:please|kindly|(?:could|would|can)\s+you(?:\s+(?:please|kindly))?'
    rf'|(?:we|i)\s+would\s+be\s+grateful\s+if\s+you\s+could)\s+'
    rf'(?:(?P<neg>not(?!\s+only\b)|never|do not|don\x27t)\s+|not only\s+)?'
    rf'(?:(?:{_URGENCY})\s+)?(?:{_REPAIR}|(?:arrange|provide)\s+{_REPAIR_NOUN})\b'
    # Do not let a generic object match the prefix of a different noun phrase.
    r'(?!\s+(?:printer|server|email|delivery|payment|message)\b)'
)
_INDIRECT_REPAIR = re.compile(
    rf'\b(?:(?:(?:we|i)\s+)?would\s+appreciate\s+{_REPAIR_NOUN}'
    rf'|(?:we|i)\s+(?:respectfully\s+)?request\s+{_REPAIR_NOUN}'
    rf'|{_REPAIR_NOUN}\s+would\s+be\s+appreciated)\b'
)
_NEXT_ACTION = re.compile(
    rf'\s*(?:,\s*|\b(?:and|but(?: also)?)\s+)(?:(?:{_URGENCY})\s+)?'
    r'(?:acknowledge|confirm|notify|update|reply|respond|send|tell|thank)\b'
)
_DEFER_REPAIR = re.compile(
    r'\b(?:whenever (?:it is )?convenient|when you have time|at your leisure|'
    r'next (?:week|month|year)|indefinitely)\b'
)
_BUILD_AS_CAUSE = (
    r'(?:the |this |your |our )?(?:build(?: failure| issue| problem)?|(?:failed|failing|broken) build)'
)
_EMAIL_CONFLICT = re.compile(
    r"\b(?:not|isn't|aren't|no\s+longer)\s+blocked\b"
    r'|\b(?:no\s+(?:build\s+(?:failure|error|issue)|issue with the build)|'
    r'build\s+(?:has\s+not\s+failed|is\s+not\s+(?:broken|failing)|failed\s+for\s+the\s+first\s+time))\b'
    r'|\b(?:issue|problem|build)\s+(?:is|was|has\s+been)\s+(?:(?:now|already)\s+)?(?:resolved|fixed)\b'
    r'|\b(?:build|it)\s+(?:(?:now|already)\s+)?(?:works|succeeds|passes)\b'
    r'|\bwe\s+can\s+(?:now\s+)?(?:proceed|continue|work)\s+(?:now|normally|as\s+normal)\b'
    r'|\bour\s+work\s+can\s+(?:now\s+)?(?:proceed|continue)\s+(?:as normal|without interruption)\b'
    r'|\bno\s+(?:action|repair|fix|intervention)\s+(?:is\s+)?(?:needed|required|necessary)\b'
    r'|\b(?:no rush|no urgency|not urgent|not a priority|no need to (?:fix|repair|resolve)|'
    r'(?:leave|keep)\s+(?:it|the build)\s+(?:unfixed|broken|unresolved))\b'
    rf'|\bblocked\b[^,;]{{0,65}},?\s*\bnot\s+(?:by|because of|due to)\s+{_BUILD_AS_CAUSE}\b'
    rf'|\b{_BUILD_AS_CAUSE}\s+(?:is not|isn\x27t|does not|doesn\x27t)\s+'
    r'(?:block(?:ing)?\s+(?:us|our work)|(?:the )?reason (?:we(?:\x27re| are) blocked|for our blockage))\b'
)
_HYPOTHETICAL = re.compile(r'\b(?:if|unless|until|once(?!\s+again\b)|when)\b')
_PAST_BUILD_FAILURE = re.compile(r'build\s+(?:failed|broke)')
_EXPLICIT_URGENCY = re.compile(
    r'\b(?:this|it|the (?:build (?:failure|issue)|issue|problem|repair))\s+is\s+(?:very\s+)?urgent\b'
)


def _asserted_email_status(pattern, parts, *, past_event=None):
    for part in parts:
        for match in pattern.finditer(part):
            markers = _HYPOTHETICAL.findall(part, 0, match.start())
            if not markers:
                return True
            # A temporal clause with a past-tense failure can report an event;
            # an if-clause with the same verb can still be hypothetical.
            if (markers == ['when'] and past_event is not None
                    and past_event.fullmatch(match[0])):
                return True
    return False


def _email_repair_requests(parts):
    urgent = False
    found = False
    conflict = False
    for part in parts:
        for pattern in (_DIRECT_REPAIR, _INDIRECT_REPAIR):
            for match in pattern.finditer(part):
                # Only scan the requested repair, not the next coordinated action.
                next_action = _NEXT_ACTION.search(part, match.end())
                end = next_action.start() if next_action else len(part)
                repair = part[match.start():end]
                if match.groupdict().get('neg') or _DEFER_REPAIR.search(repair):
                    conflict = True
                else:
                    found = True
                    urgent |= bool(_URGENT.search(repair))
    return found, urgent, conflict


def formal_content(base):
    def ev(text, reference=''):
        score, detail = base(text)
        body = (text or '').lower().replace('’', "'")
        parts = [' '.join(part.split()) for part in re.split(r'[.!?;\n]+', body)]
        build = _asserted_email_status(_BUILD_FAILURE, parts, past_event=_PAST_BUILD_FAILURE)
        blocked = _asserted_email_status(_OWN_BLOCKAGE, parts)
        request, urgent, conflict = _email_repair_requests(parts)
        urgent |= _asserted_email_status(_EXPLICIT_URGENCY, parts)
        neg = conflict or _asserted_email_status(_EMAIL_CONFLICT, parts)
        ok = build and blocked and request and urgent and not neg
        return (score if ok else min(score, .5)), (
            f'treść={build, blocked, request, urgent} sprzeczność={neg} | {detail}'
        )
    return ev


def idiom(text,reference=''):
    b=(text or '').lower()
    sentences=[s for s in re.split(r'[.!?\n]+|\b(?:for example|for instance|as in)\s*[:,]?\s*',b) if s.strip()]
    definition=sentences[0] if sentences else ''
    meaning=bool(re.search(r'\b(?:accept|face|endure|tolerate|tackle|confront|do|go ahead with)\b',definition)
                 and re.search(r'\b(?:difficult|unpleasant|painful|hard)\b',definition))
    example=any(re.search(r'\b(?:bite|bit|biting|bitten)\s+the\s+bullet\b',s) and
                re.search(r'\b(?:work|office|team|manager|boss|colleague|project|client|company|deadline|meeting|job|vendor|contract)\b',s)
                and not re.search(r'\b(?:by|and|to)\s+(?:postpon\w*|avoid\w*|delay\w*|put(?:ting)? off)\b',s)
                for s in sentences[1:])
    score=(int(meaning) + int(example)) / 2
    return score,f'znaczenie={meaning} przykład zawodowy={example}'
