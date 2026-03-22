import streamlit as st
from database import get_all_companies, add_company, get_alerts
from kafka_consumer import send_news
from aws_handler import save_report_to_s3, get_reports_from_s3
from news_fetcher import fetch_all_companies

st.set_page_config(page_title="Supply Chain Risk Monitor",
                   page_icon="🔍", layout="wide")

st.title("🔍 Supply Chain Risk Monitor")

# Auto refresh every 30 seconds
st.markdown("""<meta http-equiv="refresh" content="30">""",
            unsafe_allow_html=True)

# Sidebar
st.sidebar.header("Monitor a Company")
company_input = st.sidebar.text_input("Enter company name", key="add_company")
if st.sidebar.button("Add Company"):
    if company_input:
        result = add_company(company_input)
        if result.get("duplicate"):
            st.sidebar.warning(result["message"])
        else:
            st.sidebar.success(result["message"])
    else:
        st.sidebar.error("Please enter a company name!")

st.sidebar.divider()

st.sidebar.header("Fetch Latest News")
if st.sidebar.button("Fetch News Now"):
    with st.spinner("Fetching news from all sources..."):
        fetch_all_companies()
    st.sidebar.success("News fetched and sent to Kafka!")

st.sidebar.divider()

st.sidebar.header("Send Manual Alert")
manual_company = st.sidebar.text_input("Company", key="manual_company")
manual_headline = st.sidebar.text_area("Headline", key="manual_headline")
if st.sidebar.button("Send to Kafka"):
    if manual_company and manual_headline:
        send_news(manual_company, manual_headline, "Manual")
        st.sidebar.success("Sent to Kafka!")
    else:
        st.sidebar.error("Please fill in both fields!")

# Main layout
col1, col2 = st.columns([1, 2])

with col1:
    st.header("Companies Monitored")
    companies = get_all_companies()
    if companies:
        for company in companies:
            st.write(f"• {company}")
    else:
        st.info("No companies added yet!")

with col2:
    st.header("Risk Alerts")

    all_companies = get_all_companies()
    filter_company = st.selectbox("Filter by company", ["All"] + all_companies)

    if filter_company == "All":
        alerts = get_alerts()
    else:
        alerts = get_alerts(filter_company)

    if alerts:
        for alert in alerts:
            if alert["risk_level"] == "HIGH":
                color = "🔴"
            elif alert["risk_level"] == "MEDIUM":
                color = "🟡"
            else:
                color = "🟢"

            with st.container():
                st.markdown(
                    f"### {color} {alert['company']} — {alert['risk_level']}")
                st.write(alert['summary'])
                st.caption(f"🕐 {alert['created_at']}")

                if st.button(f"Save Report", key=alert['created_at']):
                    save_report_to_s3(alert['company'], [alert])
                    st.success("Report saved to S3!")

                st.divider()
    else:
        st.info("No alerts yet — add OpenAI credits to start analyzing!")

# News Sources Info
st.header("📡 Active News Sources")
col_a, col_b, col_c = st.columns(3)
with col_a:
    st.success("✅ NewsAPI")
with col_b:
    st.success("✅ Yahoo Finance")
with col_c:
    st.success("✅ Google News RSS")

# S3 Reports
st.header("📄 Saved Reports")
reports = get_reports_from_s3()
if reports:
    for report in reports:
        col_x, col_y = st.columns([3, 1])
        with col_x:
            st.write(f"📄 {report['filename']}")
        with col_y:
            st.caption(report['last_modified'])
else:
    st.info("No reports saved yet!")
