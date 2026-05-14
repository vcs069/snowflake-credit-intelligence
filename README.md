# ❄️ Snowflake Credit Intelligence - Enterprise Dashboard Platform

A comprehensive 12-dashboard Streamlit application for monitoring Snowflake credits, costs, and AI/ML workload optimization.

## 📊 Dashboard Overview

### Original 9 Dashboards
1. **📊 Executive Summary** - High-level account health and KPIs
2. **💰 Financial Overview** - Cost analysis and forecasting
3. **⬡ Warehouse Deep Dive** - Per-warehouse performance metrics
4. **✦ Cortex Intelligence** - AI service consumption analysis
5. **⊕ Resource Management** - Quota and storage tracking
6. **🔍 Query Analysis** - Query-level insights and performance
7. **👥 User Attribution** - Credit consumption by user/role
8. **⚡ Anomaly Detection** - Real-time alerts and monitoring
9. **◎ Optimization Roadmap** - Cost savings opportunities

### 3 NEW Advanced Dashboards
10. **🎯 User Behavior & Cost Attribution** - User consumption patterns and chargeback models
11. **🤖 Cortex Model Optimization** - AI model selection and cost efficiency
12. **📈 ML Workload Intelligence** - Cortex agents, UDFs, and workflow analysis

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Snowflake account with ACCOUNTADMIN access

### Installation

```bash
# Clone repository
git clone https://github.com/vcs069/snowflake-credit-intelligence.git
cd snowflake-credit-intelligence

# Install dependencies
pip install -r requirements.txt

# Set up secrets
cp .streamlit/secrets.toml.example .streamlit/secrets.toml
# Edit secrets.toml with your Snowflake credentials
```

### Running Locally

```bash
streamlit run streamlit_app.py
```

Visit `http://localhost:8501`

## 🧪 Quick Test

```bash
# Run app with mock data (no Snowflake connection needed)
streamlit run streamlit_app.py
```

## 📋 Key Features

### Dashboard 10: User Behavior & Cost Attribution
- **Credit Tier Segmentation** (Top 1%, 10%, 25%, Normal)
- **Query Complexity Analysis**
- **User Health Metrics** (Failure rates, activity, scan volume)
- **Chargeback Models** (By department/user)

**Key Insight:** Top 1% users typically consume 30-40% of total credits

### Dashboard 11: Cortex Model Optimization
- **Model Cost Comparison** (Arctic, Mistral Large, Mistral 7B)
- **Appropriateness Scoring** (Detects 8x cost overruns)
- **Task-Model Mapping** (Best practices)

**Model Appropriateness:**
| Task | Best Model | Cost | ⚠️ Avoid |
|------|-----------|------|----------|
| Classification | CLASSIFY_TEXT | ~0.002 cr/call | COMPLETE (0.16 cr/call) |
| Sentiment | SENTIMENT | ~0.001 cr/call | COMPLETE |
| Translation | TRANSLATE | ~0.004 cr/call | COMPLETE |

### Dashboard 12: ML Workload Intelligence
- **Workflow Pattern Detection** (Agents/UDFs, Stored Procs, CTEs)
- **Engagement Level Tracking**
- **Caching Opportunity Identification** (87.5% savings)
- **Batch Optimization** (90% savings on embeddings)

## 👥 Use Cases by Role

### CFO / Finance Director
- Executive Summary, Financial Overview, User Attribution
- Budget tracking, cost forecasting, chargeback models

### VP of Data
- Warehouse Deep Dive, User Behavior, Model Optimization
- Resource optimization, team performance

### DevOps / SRE
- Warehouse Deep Dive, Resource Management, Query Analysis, Anomaly Detection
- Performance monitoring, resource tuning

### ML / Data Science Leader
- Cortex Intelligence, Model Optimization, ML Workload Intelligence
- Cost optimization, model selection, workflow tuning

## 📁 Project Structure

```
snowflake-credit-intelligence/
├── streamlit_app.py           # Main app
├── queries.py                 # Query functions
├── requirements.txt           # Dependencies
├── .streamlit/
│   ├── config.toml
│   └── secrets.toml.example
├── tests/
│   ├── test_queries.py
│   └── conftest.py
└── README.md
```

## 🔄 Development

```bash
# Format code
black streamlit_app.py queries.py

# Lint
flake8 streamlit_app.py queries.py

# Type check
mypy streamlit_app.py queries.py
```

## 📞 Support

For issues or questions, please create a GitHub issue.
