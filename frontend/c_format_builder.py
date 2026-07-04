from grammar_parser import split_alt_into_tokens


def build_c_grammar(parsed_rules, nt_map, term_map):
    segments = []

    for lhs_name, alts in parsed_rules:
        lhs_char = nt_map.get(lhs_name, lhs_name)
        c_alts = []

        for alt in alts:
            c_tokens = []
            for tok in split_alt_into_tokens(alt):
                if tok in ('e', 'ε'):
                    c_tokens.append('e')
                elif tok in nt_map:
                    c_tokens.append(nt_map[tok])
                elif tok in term_map:
                    c_tokens.append(term_map[tok])
                elif len(tok) == 1:
                    c_tokens.append(tok)
                else:
                    c_tokens.append(tok[0])
            c_alts.append(''.join(c_tokens))

        segments.append(f"{lhs_char}->{'|'.join(c_alts)}")

    return ';'.join(segments)


def build_c_input(user_input, term_map):
    result = user_input.strip()

    for tok in sorted(term_map.keys(), key=len, reverse=True):
        if len(tok) > 1:
            result = result.replace(tok, term_map[tok])

    result = result.replace(' ', '')
    return result