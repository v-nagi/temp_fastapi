import sqlite3

from fastapi import FastAPI, Request, Form
from fastapi.responses import RedirectResponse, HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

app = FastAPI()

templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")

con = sqlite3.connect("word.db")

con.execute("""
CREATE TABLE IF NOT EXISTS word (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    question TEXT NOT NULL,
    answer TEXT NOT NULL DEFAULT ''
)
""")

con.close()

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "title": "FastAPI",
            "message": "Hello FastAPI"
        }
    )

@app.post("/word")
def create_qa(question: str = Form()):
    con = sqlite3.connect("word.db")
    con.execute(
        "INSERT INTO word (question) VALUES (?)",
        (question,),
    )
    con.commit()
    con.close()

    return RedirectResponse("/", status_code=303)
