import requests
import json

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL="llama3.2:latest"

def ai_predict(row):
    prompt= f"""
You are an expert logistics AI.
Analyze this shipment:

Origin:{row['Origin']}
Destination:{row['Destination']}
ETA: {row['ETA']} hours
Value: Rs.{row['Value']}
Priority:{row['Priority']}
Weather:{row.get('Weather','Unknown')}
Traffic:{row.get('Traffic','Unknown')}

Return ONLY JSON:
{{
"probability": number(0-1),
"risk":"Low/Medium/High",
"expected_loss":number,
"action":"text",
"reason":"text"
}}
"""
    try:
        res=requests.post(
            OLLAMA_URL,
            json={"model":MODEL,"prompt":prompt,"stream":False},
            timeout=15
        )
        text=res.json()['response']
        start=text.find("{")
        end=text.rfind("}")+1

        return json.loads(text[start:end])
    
    except:
        return{
            "probability":0.3,
            "risk":"Low",
            "expected_loss":row["Value"]*0.03,
            "action":"No action",
            "reason":"Fallback response"
        }
    
def ai_chat(query,df):
    prompt=f"""
You are a logistics AI assistant.

Data:
{df.to_string()}

Question:
{query}
"""
    res=requests.post(
        OLLAMA_URL,
        json={"model":MODEL,"prompt":prompt,"stream":False}
    )
    return res.json()['response']