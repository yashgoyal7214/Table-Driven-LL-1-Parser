import subprocess
import json
import os
import sys


def get_binary_path():
    folder = os.path.dirname(os.path.abspath(__file__))
    name = "ll1_parser.exe" if sys.platform == "win32" else "ll1_parser"
    return os.path.join(folder, name)


def run_parser(c_grammar, c_input):
    binary = get_binary_path()

    if not os.path.exists(binary):
        raise FileNotFoundError(
            f"C parser not found at:\n  {binary}\n\n"
            "Compile it first:\n"
            "  cd backend\n"
            "  gcc -O2 -Wall grammar_reader.c first_follow.c "
            "parse_table.c simulator.c json_output.c main.c "
            "-o ll1_parser"
        )

    result = subprocess.run(
        [binary, c_grammar, c_input],
        capture_output=True,
        text=True,
        timeout=10,
    )

    output = result.stdout.strip()

    if not output:
        raise RuntimeError(result.stderr or "C parser returned no output.")

    try:
        return json.loads(output)
    except json.JSONDecodeError:
        raise RuntimeError(
            f"C parser output was not valid JSON.\n"
            f"Got: {output[:200]}"
        )