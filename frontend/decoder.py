import re


def decode_rhs(rhs_chars, token_map):
    if rhs_chars == 'e':
        return 'ε'
    return ' '.join(token_map.get(c, c) for c in rhs_chars)


def decode_stack(stack_chars, token_map):
    if not stack_chars:
        return 'empty'
    return ' '.join(
        '$' if c == '$' else token_map.get(c, c)
        for c in stack_chars
    )


def decode_input(input_chars, token_map):
    if not input_chars:
        return '$'
    return ' '.join(
        '$' if c == '$' else token_map.get(c, c)
        for c in input_chars
    )


def decode_action(action_str, token_map):
    if '->' in action_str:
        for sep in [' -> ', '->']:
            if sep in action_str:
                left, right = action_str.split(sep, 1)
                left_display = token_map.get(left.strip(), left.strip())
                right_display = decode_rhs(right.strip(), token_map)
                return f"{left_display} → {right_display}"

    if action_str.startswith('Match'):
        found = re.search(r"'(.)'", action_str)
        if found:
            char = found.group(1)
            display = token_map.get(char, char)
            return f"Matched '{display}'"

    return action_str