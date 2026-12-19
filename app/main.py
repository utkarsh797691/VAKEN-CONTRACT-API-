from fastapi import FastAPI
from .database import init_db
from .routes.contracts import router as contracts_router
app = FastAPI(
    title="VAKEN-CONTRACT API",
    description="AI powered contract analysis using Gemini",
    version="0.1.0"  
)

@app.on_event("startup")
async def startup_event():
    init_db()  # Initialize the database and create indexes

@app.get("/")
async def read_root():
    return {
        "message": "VAKEN-CONTRACT API!",
        "version": "0.1.0",
        "endpoint": {
            "POST/contracts/upload": "Upload a PDF or TXT contract for analysis",
            "GET/contracts/": "Retrieve a list of all uploaded contracts",
            "GET/contracts/{id}":" Retrieve details of a specific contract by ID",
            "POST/analysis/analyze/{contract_id}":" Analyze a contract using Gemini AI",
            "GET/analysis/{analysis_id}":" Retrieve the results of a specific analysis by ID",
            "GET/analysis/contract/{contract_id}":" Retrieve all analyses for a specific contract by ID"
        }
    }

app.include_router(contracts_router)