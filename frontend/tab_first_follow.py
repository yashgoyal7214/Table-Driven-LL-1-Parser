import tkinter as tk
from tkinter import ttk
from config import WHITE, DGRAY, GREEN, ORANGE
from decoder import decode_rhs


def makeTable(parent, columns, widths, height=12):
    wrap = tk.Frame(parent, bg=WHITE)
    wrap.pack(fill="both", expand=True, padx=4, pady=4)

    tv = ttk.Treeview(wrap, columns=columns, show="headings", height=height)
    for col, w in zip(columns, widths):
        tv.heading(col, text=col)
        tv.column(col, width=w, anchor="center" if col == "#" else "w")

    sb = ttk.Scrollbar(wrap, orient="vertical", command=tv.yview)
    tv.configure(yscrollcommand=sb.set)
    tv.pack(side="left", fill="both", expand=True)
    sb.pack(side="right", fill="y")
    return tv


class FirstFollowTab:

    def build(self, parent):
        wrap = tk.Frame(parent, bg=WHITE)
        wrap.pack(fill="both", expand=True, padx=14, pady=14)

        cols = tk.Frame(wrap, bg=WHITE)
        cols.pack(fill="both", expand=True)

        lf = tk.LabelFrame(
            cols, text=" FIRST Sets ", bg=WHITE, fg=GREEN,
            font=("TkDefaultFont", 9, "bold"),
            relief="solid", bd=1
        )
        lf.pack(side="left", fill="both", expand=True, padx=(0, 6))
        self.firstTv = makeTable(lf, ["Non-Terminal", "FIRST( )"], [110, 230])

        rf = tk.LabelFrame(
            cols, text=" FOLLOW Sets ", bg=WHITE, fg=ORANGE,
            font=("TkDefaultFont", 9, "bold"),
            relief="solid", bd=1
        )
        rf.pack(side="left", fill="both", expand=True, padx=(6, 0))
        self.followTv = makeTable(rf, ["Non-Terminal", "FOLLOW( )"], [110, 230])

        tk.Label(
            wrap, text="ε = epsilon   $ = end of input",
            bg=WHITE, fg=DGRAY,
            font=("TkDefaultFont", 8)
        ).pack(anchor="w", pady=(8, 0))

    def fill(self, result, token_map):
        self.firstTv.delete(*self.firstTv.get_children())
        self.followTv.delete(*self.followTv.get_children())

        nts = result.get("grammar", {}).get("non_terminals", [])
        fst = result.get("first_sets", {})
        flw = result.get("follow_sets", {})

        for nt in nts:
            name = token_map.get(nt, nt)
            self.firstTv.insert(
                "", "end",
                values=(name, self._format_set(fst.get(nt, []), token_map))
            )
            self.followTv.insert(
                "", "end",
                values=(name, self._format_set(flw.get(nt, []), token_map))
            )

    def clear(self):
        self.firstTv.delete(*self.firstTv.get_children())
        self.followTv.delete(*self.followTv.get_children())

    def _format_set(self, members, token_map):
        parts = ["ε" if c == "e" else token_map.get(c, c) for c in members]
        return "{ " + ", ".join(parts) + " }"