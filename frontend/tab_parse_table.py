import tkinter as tk
from tkinter import ttk
from config import WHITE, OFFWHITE, MGRAY, BLUE, LBLUE, DGRAY, ROWALT
from decoder import decode_rhs


class ParseTableTab:

    def build(self, parent):
        tk.Label(
            parent, text="LL(1) Parsing Table",
            bg=WHITE, fg=BLUE,
            font=("TkDefaultFont", 10, "bold"), anchor="w"
        ).pack(fill="x", padx=14, pady=(12, 2))

        tk.Label(
            parent,
            text="Rows = Non-terminals  |  Columns = Terminals  |  Cell = rule to apply",
            bg=WHITE, fg=DGRAY, font=("TkDefaultFont", 8)
        ).pack(fill="x", padx=14)

        self.area = tk.Frame(parent, bg=WHITE)
        self.area.pack(fill="both", expand=True, padx=14, pady=10)
        self.widget = None

    def fill(self, result, token_map):
        if self.widget:
            self.widget.destroy()
            self.widget = None

        g = result.get("grammar", {})
        nts = g.get("non_terminals", [])
        trms = g.get("terminals", [])
        tbl = result.get("parsing_table", {})

        if not nts or not trms:
            return

        self.widget = self._build_scrollable_grid(nts, trms, tbl, token_map)

    def clear(self):
        if self.widget:
            self.widget.destroy()
            self.widget = None

    def _build_scrollable_grid(self, nts, trms, tbl, token_map):
        outer = tk.Frame(self.area, bg=WHITE)
        outer.pack(fill="both", expand=True)

        canvas = tk.Canvas(outer, bg=WHITE, highlightthickness=0)
        h_scroll = ttk.Scrollbar(outer, orient="horizontal", command=canvas.xview)
        v_scroll = ttk.Scrollbar(outer, orient="vertical", command=canvas.yview)

        canvas.configure(xscrollcommand=h_scroll.set, yscrollcommand=v_scroll.set)

        h_scroll.pack(side="bottom", fill="x")
        v_scroll.pack(side="right", fill="y")
        canvas.pack(side="left", fill="both", expand=True)

        grid = tk.Frame(canvas, bg=WHITE)
        canvas.create_window((0, 0), window=grid, anchor="nw")

        self._cell(grid, 0, 0, "NT  \\ T", LBLUE, BLUE, bold=True)
        for j, t in enumerate(trms):
            self._cell(grid, 0, j + 1, token_map.get(t, t), LBLUE, BLUE, bold=True)

        for i, nt in enumerate(nts):
            row_bg = ROWALT if i % 2 == 0 else WHITE
            self._cell(grid, i + 1, 0, token_map.get(nt, nt), LBLUE, BLUE, bold=True)
            nt_row = tbl.get(nt, {})

            for j, t in enumerate(trms):
                entry = nt_row.get(t, "")
                if entry and "->" in entry:
                    left, right = entry.split("->", 1)
                    text = f"{token_map.get(left, left)} → {decode_rhs(right, token_map)}"
                    self._cell(grid, i + 1, j + 1, text, "#eef4ff", BLUE)
                else:
                    self._cell(grid, i + 1, j + 1, "—", row_bg, MGRAY)

        grid.update_idletasks()
        canvas.configure(scrollregion=canvas.bbox("all"))
        return outer

    def _cell(self, grid, row, col, text, bg, fg, bold=False):
        font = ("TkDefaultFont", 8, "bold") if bold else ("TkDefaultFont", 8)
        fr = tk.Frame(grid, bg=bg, width=130, height=30)
        fr.grid(row=row, column=col, padx=1, pady=1, sticky="nsew")
        fr.pack_propagate(False)

        tk.Label(
            fr, text=text, bg=bg, fg=fg, font=font,
            anchor="center"
        ).pack(fill="both", expand=True, padx=3)