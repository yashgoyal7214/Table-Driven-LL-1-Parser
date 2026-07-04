import tkinter as tk
from tkinter import ttk, messagebox

from config import WHITE, OFFWHITE, BLUE, LBLUE
from grammar_parser import parse_grammar_text
from symbol_mapper import build_nt_map, build_term_map, build_token_map
from c_format_builder import build_c_grammar, build_c_input
from c_runner import run_parser
from input_panel import InputPanel
from result_tabs import FirstFollowTab, ParseTableTab, TraceTab, InfoTab


class App:

    def __init__(self, root):
        self.root = root
        self.tokenMap = {}

        root.title("LL(1) Parser")
        root.configure(bg=WHITE)
        root.geometry("1100x780")
        root.resizable(True, True)

        self._setupStyles()
        self._buildWindow()
        self.inputPanel.loadDefault()

    def _setupStyles(self):
        s = ttk.Style()
        s.theme_use('clam')
        s.configure("TNotebook", background=OFFWHITE, borderwidth=1)
        s.configure("TNotebook.Tab", background="#e8e8e8", foreground="#555",
                    padding=[10, 4], font=("TkDefaultFont", 9))
        s.map("TNotebook.Tab",
              background=[("selected", WHITE)],
              foreground=[("selected", BLUE)])
        s.configure("Treeview", background=WHITE, foreground="#1a1a1a",
                    fieldbackground=WHITE, rowheight=24, font=("Courier", 9))
        s.configure("Treeview.Heading", background=LBLUE, foreground=BLUE,
                    font=("TkDefaultFont", 9, "bold"), relief="flat")
        s.map("Treeview",
              background=[("selected", BLUE)],
              foreground=[("selected", WHITE)])

    def _buildWindow(self):
        bar = tk.Frame(self.root, bg=BLUE, height=38)
        bar.pack(fill="x")
        bar.pack_propagate(False)

        tk.Label(bar, text="  LL(1) Parser", bg=BLUE, fg=WHITE,
                 font=("TkDefaultFont", 12, "bold")).pack(side="left", pady=6)

        self.statusLabel = tk.Label(bar, text="", bg=BLUE, fg="#cce0ff",
                                    font=("TkDefaultFont", 9))
        self.statusLabel.pack(side="right", padx=12)

        pane = tk.PanedWindow(self.root, orient="horizontal",
                               bg=OFFWHITE, sashwidth=5,
                               sashrelief="flat", sashpad=0)
        pane.pack(fill="both", expand=True)

        self.inputPanel = InputPanel(
            pane,
            onParse=self._onParse,
            onClear=self._onClear
        )

        pane.add(self.inputPanel.frame, minsize=300, width=330)
        pane.add(self._buildTabs(pane), minsize=500)

    def _buildTabs(self, parent):
        frame = tk.Frame(parent, bg=OFFWHITE)
        nb = ttk.Notebook(frame)
        nb.pack(fill="both", expand=True, padx=8, pady=8)
        self.nb = nb

        self.tabFF = FirstFollowTab()
        self.tabTable = ParseTableTab()
        self.tabTrace = TraceTab()
        self.tabInfo = InfoTab()

        tabs = [
            ("  FIRST / FOLLOW  ", self.tabFF),
            ("  Parsing Table  ", self.tabTable),
            ("  Parse Trace  ", self.tabTrace),
            ("  Grammar Info  ", self.tabInfo),
        ]

        for label, tab in tabs:
            f = tk.Frame(nb, bg=WHITE)
            nb.add(f, text=label)
            tab.build(f)

        return frame

    def _onParse(self):
        gramText = self.inputPanel.getGrammarText()
        inputText = self.inputPanel.getInputText()

        if not gramText:
            messagebox.showwarning("Missing", "Please enter a grammar.")
            return

        if not inputText:
            messagebox.showwarning("Missing", "Please enter an input string.")
            return

        gramText = gramText.replace(" -> ", "->").replace("ε", "e")

        try:
            parsedRules = parse_grammar_text(gramText)
            ntNames = [lhs for lhs, _ in parsedRules]

            ntMap, used, ntChars = build_nt_map(ntNames)
            termMap, termChars = build_term_map(parsedRules, ntMap, used)
            tokenMap = build_token_map(ntMap, ntChars, termChars)

            cGrammar = build_c_grammar(parsedRules, ntMap, termMap)
            cInput = build_c_input(inputText, termMap)

        except Exception as err:
            messagebox.showerror("Grammar Error", str(err))
            return

        self.statusLabel.config(text=f"Parsing '{inputText}' …")
        self.root.update()

        try:
            result = run_parser(cGrammar, cInput)
        except FileNotFoundError as err:
            messagebox.showerror("Not Found", str(err))
            return
        except Exception as err:
            messagebox.showerror("Error", str(err))
            return

        self.tokenMap = tokenMap

        self.tabFF.fill(result, tokenMap)
        self.tabTable.fill(result, tokenMap)
        self.tabTrace.fill(result, tokenMap)
        self.tabInfo.fill(result, tokenMap)

        steps = result.get("parse_steps", [])
        last = steps[-1] if steps else {}

        if last.get("type") == "accept":
            self.statusLabel.config(text=f"✓  '{inputText}'  accepted")
        elif last.get("type") == "error":
            self.statusLabel.config(text=f"✗  {last.get('action','')[:50]}")
        else:
            self.statusLabel.config(text="Done")

        g = result.get("grammar", {})

        if g.get("has_conflict") or g.get("has_left_recursion"):
            self.nb.select(3)
        else:
            self.nb.select(2)

    def _onClear(self):
        self.inputPanel.loadGrammar("")
        self.inputPanel.inputVar.set("")
        self.tabFF.clear()
        self.tabTable.clear()
        self.tabTrace.clear()
        self.tabInfo.clear()
        self.statusLabel.config(text="")
        self.nb.select(0)


if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)

    root.update_idletasks()
    sw, sh = root.winfo_screenwidth(), root.winfo_screenheight()
    w, h = root.winfo_width(), root.winfo_height()

    root.geometry(f"+{(sw-w)//2}+{(sh-h)//2}")
    root.mainloop()