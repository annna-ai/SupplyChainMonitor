from pymongo import MongoClient
from urllib.parse import quote_plus
from dotenv import load_dotenv
import os
import certifi
from datetime import datetime

load_dotenv()

username = os.environ.get("MONGODB_USERNAME", "")
password = os.environ.get("MONGODB_PASSWORD", "")
cluster = os.environ.get("MONGODB_CLUSTER", "")

uri = f"mongodb+srv://{quote_plus(username)}:{quote_plus(password)}@{cluster}/"
client = MongoClient(uri, tls=True, tlsAllowInvalidCertificates=True)
db = client["supply_chain_monitor"]

companies_collection = db["companies"]
alerts_collection = db["alerts"]


def add_company(name: str):
    name = name.strip().title()
    existing = companies_collection.find_one({"name": name})
    if existing:
        return {"message": f"{name} is already being monitored!", "duplicate": True}
    companies_collection.insert_one({
        "name": name,
        "added_at": datetime.now(),
        "active": True
    })
    return {"message": f"{name} added for monitoring!", "duplicate": False}


def get_all_companies():
    companies = companies_collection.find({"active": True})
    return [c["name"] for c in companies]


def save_alert(company: str, risk_level: str, summary: str, source: str = "Unknown"):
    alerts_collection.insert_one({
        "company": company,
        "risk_level": risk_level,
        "summary": summary,
        "source": source,
        "created_at": datetime.now()
    })


def get_alerts(company: str = None):
    query = {"company": company} if company else {}
    alerts = alerts_collection.find(query).sort("created_at", -1).limit(50)
    return [
        {
            "company": a["company"],
            "risk_level": a["risk_level"],
            "summary": a["summary"],
            "source": a.get("source", "Unknown"),
            "created_at": str(a["created_at"])
        }
        for a in alerts
    ]