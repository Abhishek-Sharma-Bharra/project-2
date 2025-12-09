# file: scientific_calculator.py
import tkinter as tk
import math

#  Safe evaluator: only allow math + basic operators 
ALLOWED_NAMES = {
    # constants
    "pi": math.pi,
    "e": math.e,
    # functions
    "sin": math.sin,
    "cos": math.cos,
    "tan": math.tan,
    "asin": math.asin,
    "acos": math.acos,
    "atan": math.atan,
    "sqrt": math.sqrt,
    "log": math.log10, 
    "ln": math.log,    
    "exp": math.exp,
    "pow": math.pow,
    "abs": abs,
    "round": round,
}

def safe_eval(expr: str):
    # Replace caret ^ with ** for power (user friendly)
    expr = expr.replace("^", "**")
    # Protect: only allowed names, no builtins
    return eval(expr, {"__builtins__": None}, ALLOWED_NAMES)

# ----- App -----
class SciCalculator(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Abhishek's Scientific Calculator")
        self.geometry("420x560")
        self.resizable(False, False)
        self.configure(bg="#121212")

        # Display
        self.entry = tk.Entry(
            self,
            font=("Consolas", 22),
            bg="#1f1f1f",
            fg="#eaeaea",
            insertbackground="#eaeaea",
            borderwidth=8,
            relief="flat",
            justify="right"
        )
        self.entry.pack(fill="x", padx=12, pady=12, ipady=10)

        # Status line
        self.status = tk.Label(
            self, text="Ready", font=("Consolas", 10),
            bg="#121212", fg="#8f8f8f", anchor="e"
        )
        self.status.pack(fill="x", padx=12)

        # Keyboard bindings
        self.bind("<Return>", lambda e: self.evaluate())
        self.bind("<KP_Enter>", lambda e: self.evaluate())
        self.bind("<Escape>", lambda e: self.clear())
        self.bind("<BackSpace>", lambda e: self.backspace())
        for char in "0123456789.+-*/()^":
            self.bind(char, lambda e, c=char: self.type_char(c))
        # letters for functions
        for char in "abcdefghijklmnopqrstuvwxyz":
            self.bind(char, lambda e, c=char: self.type_char(c))

        # Layout frames
        self.make_buttons()

    # ----- Actions -----
    def type_char(self, c):
        self.entry.insert(tk.END, c)

    def add_text(self, text):
        self.entry.insert(tk.END, text)

    def clear(self):
        self.entry.delete(0, tk.END)
        self.status.config(text="Cleared")

    def backspace(self):
        text = self.entry.get()
        if text:
            self.entry.delete(len(text)-1, tk.END)

    def evaluate(self):
        expr = self.entry.get().strip()
        if not expr:
            self.status.config(text="Empty")
            return
        try:
            result = safe_eval(expr)
            # Format result: strip trailing .0 for integers
            if isinstance(result, float) and result.is_integer():
                result = int(result)
            self.entry.delete(0, tk.END)
            self.entry.insert(tk.END, str(result))
            self.status.config(text="OK")
        except Exception:
            self.entry.delete(0, tk.END)
            self.entry.insert(tk.END, "Error")
            self.status.config(text="Error")

    # ----- UI -----
    def make_buttons(self):
        # Color palette
        colors = {
            "num": "#2b2b2b",
            "op": "#3949ab",
            "fn": "#00897b",
            "ctrl": "#e53935",
            "eq": "#fb8c00",
            "text": "#eaeaea",
            "active": "#3a3a3a"
        }

        def mk_btn(parent, text, bg, cmd, w=6, h=2):
            return tk.Button(
                parent, text=text,
                font=("Consolas", 16, "bold"),
                bg=bg, fg=colors["text"],
                activebackground=colors["active"],
                relief="flat",
                width=w, height=h,
                command=cmd
            )

        grid = tk.Frame(self, bg="#121212")
        grid.pack(fill="both", expand=True, padx=10, pady=6)

        rows = [
            # Control row
            [("C", colors["ctrl"], self.clear),
             ("⌫", colors["ctrl"], self.backspace),
             ("(", colors["op"], lambda: self.add_text("(")),
             (")", colors["op"], lambda: self.add_text(")"))],

            # Function row 1
            [("sin", colors["fn"], lambda: self.add_text("sin(")),
             ("cos", colors["fn"], lambda: self.add_text("cos(")),
             ("tan", colors["fn"], lambda: self.add_text("tan(")),
             ("√", colors["fn"], lambda: self.add_text("sqrt("))],

            # Function row 2
            [("log", colors["fn"], lambda: self.add_text("log(")),
             ("ln", colors["fn"], lambda: self.add_text("ln(")),
             ("exp", colors["fn"], lambda: self.add_text("exp(")),
             ("xʸ", colors["fn"], lambda: self.add_text("^"))],

            # Constants
            [("π", colors["fn"], lambda: self.add_text("pi")),
             ("e", colors["fn"], lambda: self.add_text("e")),
             ("abs", colors["fn"], lambda: self.add_text("abs(")),
             ("round", colors["fn"], lambda: self.add_text("round("))],

            # Numbers + ops
            [("7", colors["num"], lambda: self.add_text("7")),
             ("8", colors["num"], lambda: self.add_text("8")),
             ("9", colors["num"], lambda: self.add_text("9")),
             ("/", colors["op"], lambda: self.add_text("/"))],

            [("4", colors["num"], lambda: self.add_text("4")),
             ("5", colors["num"], lambda: self.add_text("5")),
             ("6", colors["num"], lambda: self.add_text("6")),
             ("*", colors["op"], lambda: self.add_text("*"))],

            [("1", colors["num"], lambda: self.add_text("1")),
             ("2", colors["num"], lambda: self.add_text("2")),
             ("3", colors["num"], lambda: self.add_text("3")),
             ("-", colors["op"], lambda: self.add_text("-"))],

            [("0", colors["num"], lambda: self.add_text("0")),
             (".", colors["num"], lambda: self.add_text(".")),
             ("=", colors["eq"], self.evaluate),
             ("+", colors["op"], lambda: self.add_text("+"))],
        ]

        # Build grid
        for r, row in enumerate(rows):
            for c, (text, bg, cmd) in enumerate(row):
                btn = mk_btn(grid, text, bg, cmd)
                btn.grid(row=r, column=c, padx=6, pady=6, sticky="nsew")

        # Grid expand
        for i in range(8):
            grid.rowconfigure(i, weight=1)
        for j in range(4):
            grid.columnconfigure(j, weight=1)

# -- Run --
if __name__ == "__main__":
    app = SciCalculator()
    app.mainloop()
