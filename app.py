from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel
from dotenv import load_dotenv
from agent import run_agent

load_dotenv()

app = FastAPI()

class Query(BaseModel):
    query: str

@app.post("/research")
def research(body: Query):
    run_agent(body.query)
    return FileResponse(
        path="output.pdf",
        media_type="application/pdf",
        filename="research.pdf"
    )
