# 🔍 Supply Chain Risk Monitor

An AI-powered real-time supply chain risk monitoring system that automatically ingests news from multiple sources, analyzes risk using AI, and displays live alerts on an interactive dashboard.

## 🚀 What It Does
- Monitors companies for supply chain risks in real time
- Pulls news automatically every 30 minutes from 3 sources
- Uses AI to classify each headline as HIGH, MEDIUM, or LOW risk
- Stores all alerts and generates reports automatically
- Displays everything on a live interactive dashboard

## 🛠️ Tech Stack
| Tool | Purpose |
|---|---|
| **FastAPI** | Backend REST API |
| **MongoDB Atlas** | Cloud database for alerts and companies |
| **Apache Kafka** | Real-time data streaming pipeline |
| **LangChain + OpenAI GPT** | AI-powered risk analysis |
| **AWS S3** | Cloud storage for generated reports |
| **Streamlit** | Interactive live dashboard |
| **NewsAPI** | Real-time news headlines |
| **Yahoo Finance** | Financial news and stock data |
| **Google News RSS** | Broad news coverage |
| **Docker** | Kafka containerization |
| **Python** | Core language |

## ⚙️ How It Works
1. **News Fetcher** pulls headlines from NewsAPI, Yahoo Finance, and Google News every 30 minutes
2. **Kafka** streams all headlines in real time
3. **LangChain + OpenAI** analyzes each headline and assigns a risk level
4. **MongoDB** stores all alerts with company, risk level, summary and source
5. **AWS S3** saves detailed JSON reports for each company
6. **Streamlit Dashboard** displays everything live with filtering by company

## 📦 Installation

### Prerequisites
- Python 3.13+
- Docker Desktop
- MongoDB Atlas account
- OpenAI API key
- NewsAPI key
- AWS account

### Setup
```bash
# Clone the repo
git clone https://github.com/yourusername/SupplyChainMonitor.git
cd SupplyChainMonitor

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip3 install -r requirements.txt

# Add your API keys to .env
cp .env.example .env

# Start Kafka
docker-compose up -d

# Run the dashboard
streamlit run dashboard.py
```

## 🔑 Environment Variables
Create a `.env` file with:
```
OPENAI_API_KEY=your_openai_key
MONGODB_USERNAME=your_mongodb_username
MONGODB_PASSWORD=your_mongodb_password
MONGODB_CLUSTER=your_cluster_address
AWS_ACCESS_KEY_ID=your_aws_key
AWS_SECRET_ACCESS_KEY=your_aws_secret
AWS_BUCKET_NAME=supply-chain-monitor-reports
NEWS_API_KEY=your_newsapi_key
```

## 🖥️ Running the Full Pipeline
Open 3 terminals and run:
```bash
# Terminal 1 - Start Kafka consumer
python3 kafka_consumer.py

# Terminal 2 - Start news fetcher
python3 news_fetcher.py

# Terminal 3 - Start dashboard
streamlit run dashboard.py
```

## 📊 Dashboard Features
- Add companies to monitor
- Fetch latest news manually
- Send manual news alerts
- Filter alerts by company
- Color coded risk levels (🔴 HIGH, 🟡 MEDIUM, 🟢 LOW)
- See which news source each alert came from
- Save reports to AWS S3
- View all saved reports