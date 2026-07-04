import tkinter as tk
from tkinter import ttk
from config import (WHITE, OFFWHITE, BLUE, LBLUE, DGRAY,
                     ROW_COLOURS, ACTION_COLOURS)
from decoder import decode_stack, decode_input, decode_action
from tab_first_follow import makeTable


class TraceTab:

    def __init__(self):
        self.steps = []
        self.token_map = {}
        self.step_index = 0
        self.play_job = None
        self.root = None

    def build(self, parent):
        self.root = parent.winfo_toplevel()

        top_bar = tk.Frame(parent, bg=OFFWHITE, height=36)
        top_bar.pack(fill="x")
        top_bar.pack_propagate(False)

        self.step_lbl = tk.Label(
            top_bar, text="—", bg=OFFWHITE, fg=DGRAY,
            font=("TkDefaultFont", 9, "bold")
        )
        self.step_lbl.pack(side="left", padx=12)

        self.act_lbl = tk.Label(
            top_bar, text="", bg=OFFWHITE, fg=DGRAY,
            font=("Courier", 9)
        )
        self.act_lbl.pack(side="right", padx=12)

        self.tv = makeTable(
            parent,
            ["#", "Stack  (top→left)", "Remaining Input", "Action"],
            [34, 210, 190, 340],
            height=18
        )

        for tag, (bg, fg) in ROW_COLOURS.items():
            self.tv.tag_configure(tag, background=bg, foreground=fg)

        self.tv.tag_configure("cur", background=BLUE, foreground=WHITE)

        self._build_nav_bar(parent)

    def fill(self, result, token_map):
        self.steps = result.get("parse_steps", [])
        self.token_map = token_map
        self.step_index = 0
        self.tv.delete(*self.tv.get_children())

        for i, s in enumerate(self.steps):
            self.tv.insert(
                "", "end", iid=str(i),
                values=(
                    i + 1,
                    decode_stack(s.get("stack", ""), token_map),
                    decode_input(s.get("input", ""), token_map),
                    decode_action(s.get("action", ""), token_map)
                ),
                tags=(s.get("type", ""),)
            )

        if self.steps:
            self._highlight(0)
            self._update_counter()

    def clear(self):
        self._stop_play()
        self.tv.delete(*self.tv.get_children())
        self.steps = []
        self.step_index = 0
        self.token_map = {}
        self.step_lbl.config(text="—")
        self.act_lbl.config(text="")

    def _go(self, idx):
        self.step_index = max(0, min(idx, len(self.steps) - 1))
        self._highlight(self.step_index)
        self._update_counter()

    def _highlight(self, idx):
        rows = self.tv.get_children()
        if not rows:
            return

        for r in rows:
            self.tv.item(
                r,
                tags=[t for t in self.tv.item(r, "tags") if t != "cur"]
            )

        if 0 <= idx < len(rows):
            r = rows[idx]
            self.tv.item(r, tags=list(self.tv.item(r, "tags")) + ["cur"])
            self.tv.see(r)

            s = self.steps[idx]
            act = decode_action(s.get("action", ""), self.token_map)
            col = ACTION_COLOURS.get(s.get("type", ""), DGRAY)
            self.act_lbl.config(text=act, fg=col)

    def _update_counter(self):
        self.step_lbl.config(
            text=f"Step {self.step_index + 1} / {len(self.steps)}"
        )

    def _show_all(self):
        self.tv.selection_remove(self.tv.selection())
        self.step_lbl.config(text="All steps")

    def _toggle_play(self):
        if self.play_job:
            self._stop_play()
        else:
            self.play_btn.config(text="⏸ Pause")
            self._auto_advance()

    def _stop_play(self):
        if self.play_job:
            self.root.after_cancel(self.play_job)
            self.play_job = None
        self.play_btn.config(text="▷ Play")

    def _auto_advance(self):
        if self.step_index >= len(self.steps) - 1:
            self._stop_play()
            return
        self._go(self.step_index + 1)
        self.play_job = self.root.after(700, self._auto_advance)

    def _build_nav_bar(self, parent):
        nav = tk.Frame(parent, bg=OFFWHITE, height=40)
        nav.pack(fill="x")
        nav.pack_propagate(False)

        bs = dict(
            bg=WHITE, fg=DGRAY, relief="solid", bd=1,
            font=("TkDefaultFont", 9), padx=10, pady=3,
            cursor="hand2", activebackground=LBLUE
        )

        tk.Button(nav, text="|◀", command=lambda: self._go(0), **bs).pack(side="left", padx=(10, 2), pady=8)
        tk.Button(nav, text="◀", command=lambda: self._go(self.step_index - 1), **bs).pack(side="left", padx=2, pady=8)
        tk.Button(nav, text="▶", command=lambda: self._go(self.step_index + 1), **bs).pack(side="left", padx=2, pady=8)
        tk.Button(nav, text="▶|", command=lambda: self._go(len(self.steps) - 1), **bs).pack(side="left", padx=2, pady=8)

        self.play_btn = tk.Button(nav, text="▷ Play", command=self._toggle_play, **bs)
        self.play_btn.pack(side="left", padx=(14, 2), pady=8)

        tk.Button(nav, text="Show All", command=self._show_all, **bs).pack(
            side="right", padx=10, pady=8
        )