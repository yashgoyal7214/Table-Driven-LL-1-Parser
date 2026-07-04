WHITE = "#ffffff"
OFFWHITE = "#f5f5f5"
LGRAY = "#e8e8e8"
MGRAY = "#cccccc"
DGRAY = "#555555"
BLACK = "#1a1a1a"
BLUE = "#2c5fad"
LBLUE = "#dce8f8"
GREEN = "#1a7a3c"
RED = "#b0120a"
ORANGE = "#b85c00"
ROWALT = "#f0f4fb"

ROW_COLOURS = {
    "match": ("#edfaf1", GREEN),
    "produce": ("#eef4ff", BLUE),
    "error": ("#fdf0f0", RED),
    "accept": ("#fffbe6", ORANGE),
}

ACTION_COLOURS = {
    "match": GREEN,
    "produce": BLUE,
    "error": RED,
    "accept": ORANGE,
}

EXAMPLES = [
    (
        "Arithmetic (E → T E')",
        "E -> T E'\nE' -> + T E' | e\nT -> F T'\nT' -> * F T' | e\nF -> ( E ) | id",
    ),
    (
        "Balanced ab (S → a S b | e)",
        "S -> a S b | e",
    ),
]