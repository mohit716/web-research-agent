from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel
from dotenv import load_dotenv
from agent import run_agent

load_dotenv()

app = FastAPI()

class Query(BaseModel):
    query: str

@app.get("/")
def index():
    return FileResponse("index.html")

@app.post("/research")
def research(body: Query):
    filename = run_agent(body.query)
    return FileResponse(
        path=filename,
        media_type="application/pdf",
        filename="research.pdf"
    )
