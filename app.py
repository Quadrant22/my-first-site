import os
from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()
VERSION = os.getenv("APP_VERSION", "v0.1.2")


@app.get("/", response_class=HTMLResponse)
def home(a: float = 0, b: float = 0, op: str = "add"):
    ops = {
        "add": ("+", a + b),
        "sub": ("-", a - b),
        "mul": ("×", a * b),
        "div": ("÷", "Error: division by zero" if b == 0 else a / b),
    }
    symbol, result = ops.get(op, ("+", a + b))

    return f"""
    <html>
      <head><title>My First Site</title></head>
      <body style="font-family: sans-serif; max-width: 520px; margin: 40px auto;">
        <h1>Hello world! My Python app is live. ({VERSION})</h1>

        <h2>Calculator</h2>
        <form method="get" action="/">
          <input type="number" step="any" name="a" value="{a}" required>
          <select name="op">
            <option value="add" {"selected" if op == "add" else ""}>+</option>
            <option value="sub" {"selected" if op == "sub" else ""}>-</option>
            <option value="mul" {"selected" if op == "mul" else ""}>×</option>
            <option value="div" {"selected" if op == "div" else ""}>÷</option>
          </select>
          <input type="number" step="any" name="b" value="{b}" required>
          <button type="submit">=</button>
        </form>

        <p><strong>Result:</strong> {a} {symbol} {b} = <strong>{result}</strong></p>
      </body>
    </html>
    """
