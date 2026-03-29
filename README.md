SLA Guard – GenAI Logistics Intelligence System

Predict → Optimize → Save Money

SLA Guard is an AI + GenAI powered logistics optimization system that predicts delivery risks, estimates financial loss, and provides intelligent decision-making using LLMs (Ollama / Llama 3).

-Problem

Logistics companies face:

1. Delivery delays due to traffic, weather, route issues
2. High penalties from SLA violations
3. No predictive intelligence
4. Manual & reactive decision-making

Result: Losses + inefficiency

--Solution

SLA Guard transforms logistics into:

Reactive → Predictive → Intelligent

It provides:

✔ Delay prediction
✔ Risk probability
✔ Expected financial loss
✔ AI-generated decisions
✔ Real-time dashboard

Features
🔹 Smart Shipment System
Add shipment manually
Upload CSV data
Store & manage database
🔹 AI Risk Prediction
Calculates delay probability
Classifies:
Low
Medium
High risk
🔹 Financial Intelligence
    1. Expected Loss (AI predicted)
    2. Actual Loss (user confirmed)    
    3. Comparison analytics
🔹 GenAI Decision Engine
      Powered by Ollama (Llama 3)

Generates:

Action (reroute / delay / no action)
Reasoning (AI explanation)
🔹 AI Chat Assistant

Ask questions like:

“Which shipment is risky?”
“How to reduce loss?”
🔹 Premium Dashboard UI
KPI cards
Charts
Risk visualization
Clean modern design
 Architecture
User Input (UI)
      ↓
Database (CSV)
      ↓
Sentry Agent (Weather + Traffic)
      ↓
Risk Agent (Probability + Risk)
      ↓
AI Agent (LLM via Ollama)
      ↓
Coordinator
      ↓
Dashboard + Chat UI
 Tech Stack
Layer	Technology
Frontend	Streamlit
Backend	Python
Data Processing	Pandas
AI Model	Ollama (Llama 3)
Storage	CSV / Local DB
APIs	Weather / Traffic (extendable)
  1. Installation
      Clone Repo
git clone https://github.com/your-username/SLA-Guard.git
cd SLA-Guard
 2. Install Requirements
    pip install -r requirements.txt
  3. Install Ollama

Then run:

ollama run llama3
4. Run App
streamlit run app.py
 Folder Structure
SLA_Guard/
│
├── app.py
├── requirements.txt
│
├── agents/
│   ├── sentry_agent.py
│   ├── risk_agent.py
│   ├── ai_agent.py
│
├── data/
│   └── user_data.csv
 Workflow
Add / Upload shipment
System enriches data (weather, traffic)
Risk engine predicts delay probability
Expected loss calculated
AI suggests action
User confirms delay → actual loss updated
Dashboard displays insights
