from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()
VERSION = "v0.1.1"

@app.get("/", response_class=HTMLResponse)
def home():
    return f"<h1>Hello world! My Python app is live. ({VERSION})</h1>"
