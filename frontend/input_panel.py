import tkinter as tk
from tkinter import ttk, scrolledtext
from config import (WHITE, OFFWHITE, LGRAY, DGRAY, BLACK,
                    BLUE, LBLUE, EXAMPLES)


class InputPanel:

    def __init__(self, parent, onParse, onClear):
        self.frame = tk.Frame(parent, bg=WHITE)
        self._on_parse = onParse
        self._on_clear = onClear
        self._build()

    def getGrammarText(self):
        return self.grammarBox.get("1.0", "end").strip()

    def getInputText(self):
        return self.inputVar.get().strip()

    def loadGrammar(self, text):
        self.grammarBox.delete("1.0", "end")
        self.grammarBox.insert("1.0", text)

    def loadDefault(self):
        self.loadGrammar(
            "E -> T E'\nE' -> + T E' | e\n"
            "T -> F T'\nT' -> * F T' | e\nF -> ( E ) | id"
        )
        self.inputVar.set("id + id * id")

    def _build(self):
        f = self.frame
        self._addLabel(f, "Grammar Rules", big=True)
        self._addLabel(f, "One rule per line.  Use | for alternatives.  ε → e")

        self.grammarBox = scrolledtext.ScrolledText(
            f, height=11, font=("Courier", 9),
            bg=OFFWHITE, fg=BLACK, relief="solid", bd=1,
            wrap="none", undo=True, highlightthickness=0)
        self.grammarBox.pack(fill="x", padx=12, pady=(4, 10))

        ttk.Separator(f, orient="horizontal").pack(fill="x", padx=12)
        self._addLabel(f, "Input String", big=True, pady=(10, 2))
        self._addLabel(f, 'e.g.  "id + id * id"   or   "( id )"')

        self.inputVar = tk.StringVar()
        entry = tk.Entry(
            f, textvariable=self.inputVar,
            font=("Courier", 10), bg=OFFWHITE, fg=BLACK,
            relief="solid", bd=1
        )
        entry.pack(fill="x", padx=12, pady=(4, 10))
        entry.bind("<Return>", lambda e: self._on_parse())

        ttk.Separator(f, orient="horizontal").pack(fill="x", padx=12)
        self._addButtons(f)

        ttk.Separator(f, orient="horizontal").pack(fill="x", padx=12)
        self._addLabel(f, "Examples", color=DGRAY, pady=(8, 2))
        self._addExamples(f)

    def _addLabel(self, parent, text, big=False, color=BLUE, pady=(0, 0)):
        font = ("TkDefaultFont", 10, "bold") if big else ("TkDefaultFont", 8)
        fg = color if big else DGRAY
        tk.Label(
            parent, text=text, bg=WHITE, fg=fg,
            font=font, anchor="w"
        ).pack(fill="x", padx=12, pady=pady)

    def _addButtons(self, parent):
        row = tk.Frame(parent, bg=WHITE)
        row.pack(fill="x", padx=12, pady=10)

        tk.Button(
            row, text="Parse →", command=self._on_parse,
            bg=BLUE, fg=WHITE, relief="flat",
            font=("TkDefaultFont", 10, "bold"),
            padx=16, pady=5, cursor="hand2",
            activebackground="#1a3d80"
        ).pack(side="left")

        tk.Button(
            row, text="Clear", command=self._on_clear,
            bg=LGRAY, fg=DGRAY, relief="flat",
            font=("TkDefaultFont", 9),
            padx=12, pady=5, cursor="hand2"
        ).pack(side="left", padx=(8, 0))

    def _addExamples(self, parent):
        for label, gram in EXAMPLES:
            tk.Button(
                parent, text=label,
                command=lambda g=gram: self.loadGrammar(g),
                bg=WHITE, fg=BLUE, relief="flat",
                font=("TkDefaultFont", 9),
                anchor="w", padx=12, pady=3, cursor="hand2",
                activebackground=LBLUE
            ).pack(fill="x")