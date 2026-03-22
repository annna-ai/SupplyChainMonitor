from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from database import save_alert
from dotenv import load_dotenv
import os

load_dotenv()

llm = ChatOpenAI(
    openai_api_key=os.environ.get("OPENAI_API_KEY"),
    model="gpt-3.5-turbo",
    temperature=0
)

prompt = PromptTemplate(
    input_variables=["company", "headline"],
    template="""
    You are a supply chain risk analyst. Analyze this news headline about {company} and determine the risk level.

    Headline: {headline}

    Respond in this exact format:
    RISK_LEVEL: (HIGH, MEDIUM, or LOW)
    SUMMARY: (one sentence explaining the risk)
    """
)


def analyze_news(company: str, headline: str):
    chain = prompt | llm
    result = chain.invoke({"company": company, "headline": headline})

    lines = result.content.strip().split('\n')
    risk_level = lines[0].replace("RISK_LEVEL: ", "").strip()
    summary = lines[1].replace("SUMMARY: ", "").strip()

    print(f"Company: {company}")
    print(f"Risk Level: {risk_level}")
    print(f"Summary: {summary}")

    save_alert(company, risk_level, summary)

    return {"risk_level": risk_level, "summary": summary}
