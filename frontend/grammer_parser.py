def parse_grammar_text(text):
    rules = []
    for line in text.strip().splitlines():
        line = line.strip()
        if not line or '->' not in line:
            continue
        left, right = line.split('->', 1)
        lhs = left.strip()
        alts = [a.strip() for a in right.split('|')]
        rules.append((lhs, alts))
    return rules


def get_nt_names(parsed_rules):
    seen = set()
    names = []
    for lhs, _ in parsed_rules:
        if lhs not in seen:
            names.append(lhs)
            seen.add(lhs)
    return names


def split_alt_into_tokens(alt):
    if alt in ('e', 'ε', ''):
        return ['e']
    return alt.split()