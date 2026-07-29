from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

load_dotenv()

from backend.api.attacks import router as attacks_router
from backend.api.campaigns import router as campaigns_router
from backend.api.health import router as health_router
from backend.api.reports import router as reports_router

app = FastAPI(
    title="LLM Red-Teaming & Prompt Injection Testbed",
    version="1.0.0",
    description=(
        "Automated security evaluation platform for assessing LLM "
        "applications against prompt injection, jailbreak attempts, "
        "malicious code comments, and data exfiltration attacks."
    ),
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health_router)
app.include_router(attacks_router)
app.include_router(campaigns_router)
app.include_router(reports_router)


@app.get("/")
def root():
    return {"message": "Welcome to the LLM Red-Teaming & Prompt Injection Testbed API"}
