from grammar_parser import split_alt_into_tokens

SPARE_UPPERCASE = list("PQRUVWXYZ")


def build_nt_map(nt_names):
    used_chars = {'e'}
    nt_map = {}
    char_to_name = {}

    spare_idx = 0
    for name in nt_names:
        if len(name) == 1 and name.isupper():
            nt_map[name] = name
            used_chars.add(name)
        else:
            while spare_idx < len(SPARE_UPPERCASE) and SPARE_UPPERCASE[spare_idx] in used_chars:
                spare_idx += 1
            if spare_idx < len(SPARE_UPPERCASE):
                letter = SPARE_UPPERCASE[spare_idx]
                spare_idx += 1
                nt_map[name] = letter
                char_to_name[letter] = name
                used_chars.add(letter)

    return nt_map, used_chars, char_to_name


def build_term_map(parsed_rules, nt_map, used_chars):
    term_map = {}
    char_to_name = {}

    next_lower = ord('a')

    for _, alts in parsed_rules:
        for alt in alts:
            for tok in split_alt_into_tokens(alt):
                if tok in ('e', 'ε') or tok in nt_map:
                    continue
                if len(tok) == 1:
                    term_map[tok] = tok
                    if tok not in char_to_name:
                        char_to_name[tok] = tok
                    used_chars.add(tok)
                elif tok not in term_map:
                    while next_lower <= ord('z') and (
                        chr(next_lower) in used_chars or chr(next_lower).isupper()
                    ):
                        next_lower += 1
                    if next_lower <= ord('z'):
                        letter = chr(next_lower)
                        next_lower += 1
                        term_map[tok] = letter
                        char_to_name[letter] = tok
                        used_chars.add(letter)

    return term_map, char_to_name


def build_token_map(nt_map, nt_char_to_name, term_char_to_name):
    token_map = {}
    token_map.update(nt_char_to_name)
    token_map.update(term_char_to_name)
    for name, char in nt_map.items():
        token_map[char] = name
    return token_map