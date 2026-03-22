from fastapi import FastAPI
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI(title="Supply Chain Risk Monitor")


@app.get("/")
def root():
    return {"message": "Supply Chain Risk Monitor is running"}


@app.get("/companies")
def get_companies():
    return {"companies": []}


@app.post("/companies/{company_name}")
def add_company(company_name: str):
    return {"message": f"{company_name} added for monitoring"}


@app.get("/alerts")
def get_alerts():
    return {"alerts": []}


@app.get("/alerts/{company_name}")
def get_alerts_by_company(company_name: str):
    return {"company": company_name, "alerts": []}
