import os
from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()
VERSION = os.getenv("APP_VERSION", "v0.3.0")
@app.get("/health")
def health():
    return {"status": "ok", "version": VERSION}


@app.get("/convert")
def convert(value: float, unit: str = "c_to_f"):
    conversions = {
        "c_to_f": ("F", round((value * 9 / 5) + 32, 2)),
        "f_to_c": ("C", round((value - 32) * 5 / 9, 2)),
        "km_to_mi": ("mi", round(value * 0.621371, 4)),
        "mi_to_km": ("km", round(value / 0.621371, 4)),
    }
    label, result = conversions.get(unit, ("F", round((value * 9 / 5) + 32, 2)))
    return {"input": value, "unit": unit, "output_unit": label, "result": result}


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

        <h2>Unit Converter API</h2>
        <form method="get" action="/convert">
          <input type="number" step="any" name="value" value="100" required>
          <select name="unit">
            <option value="c_to_f">C to F</option>
            <option value="f_to_c">F to C</option>
            <option value="km_to_mi">km to mi</option>
            <option value="mi_to_km">mi to km</option>
          </select>
          <button type="submit">Convert</button>
        </form>
        <p>Try <a href="/convert?value=100&unit=c_to_f">/convert?value=100&amp;unit=c_to_f</a></p>
        <p>Health: <a href="/health">/health</a></p>
      </body>
    </html>
    """
