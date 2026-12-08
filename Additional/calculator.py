import ast
import operator as op
import tkinter as tk

# Safe math evaluator to avoid raw eval() vulnerabilities
OPERATORS = {
    ast.Add: op.add,
    ast.Sub: op.sub,
    ast.Mult: op.mul,
    ast.Div: op.truediv,
}


def safe_eval(expr):
  def _eval(node):
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
      return node.value
    elif isinstance(node, ast.BinOp) and type(node.op) in OPERATORS:
      return OPERATORS[type(node.op)](_eval(node.left), _eval(node.right))
    elif isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
      return -_eval(node.operand)
    raise ValueError("Invalid expression")

  tree = ast.parse(expr, mode="eval")
  return _eval(tree.body)


class CalculatorApp:

  def __init__(self, root):
    self.root = root
    self.root.title("Calculator")
    self.root.resizable(False, False)
    self.root.configure(bg="#1e1e1e")
    self.expression = ""

    # Display Screen
    self.display_var = tk.StringVar()
    display = tk.Entry(
        root,
        textvariable=self.display_var,
        font=("Arial", 24),
        bg="#FF9595",
        fg="#ffffff",
        bd=0,
        justify="right",
        state="readonly",
        readonlybackground="#2d2d2d",
    )
    display.grid(row=0, column=0, columnspan=4, padx=10, pady=15, ipady=10)

    # Button Layout Grid
    buttons = [
        ["C", "⌫", "/", "*"],
        ["7", "8", "9", "-"],
        ["4", "5", "6", "+"],
        ["1", "2", "3", "="],
        ["0", "."],
    ]

    for r_idx, row in enumerate(buttons, start=1):
      for c_idx, char in enumerate(row):
        bg_color = "#ff9500" if char in {"/", "*", "-", "+", "="} else "#3a3a3a"
        if char in {"C", "⌫"}:
          bg_color = "#5c5c5c"

        btn = tk.Button(
            root,
            text=char,
            font=("Arial", 16),
            bg=bg_color,
            fg="#ffffff",
            bd=0,
            width=5,
            height=2,
            command=lambda c=char: self.on_button_click(c),
        )
        # Make '0' span two columns and '=' span two rows
        if char == "0":
          btn.grid(
              row=r_idx,
              column=0,
              columnspan=2,
              sticky="nsew",
              padx=3,
              pady=3,
          )
        elif char == ".":
          btn.grid(row=r_idx, column=2, sticky="nsew", padx=3, pady=3)
        elif char == "=":
          btn.grid(
              row=r_idx, column=3, rowspan=2, sticky="nsew", padx=3, pady=3
          )
        else:
          btn.grid(row=r_idx, column=c_idx, sticky="nsew", padx=3, pady=3)

  def on_button_click(self, char):
    if char == "C":
      self.expression = ""
    elif char == "⌫":
      self.expression = self.expression[:-1]
    elif char == "=":
      try:
        result = safe_eval(self.expression)
        # Format clean integers without .0
        self.expression = str(
            int(result) if result == int(result) else round(result, 8)
        )
      except Exception:
        self.expression = "Error"
    else:
      if self.expression == "Error":
        self.expression = ""
      self.expression += char

    self.display_var.set(self.expression)


if __name__ == "__main__":
  root = tk.Tk()
  app = CalculatorApp(root)
  root.mainloop()
