from agents.ai_agent import ai_predict

def process_risk(df):
    probs,risks,losses,actions,reasons =[],[],[],[],[]

    for _,row in df.iterrows():
        ai=ai_predict(row)

        probs.append(ai.get("probability",0.3))
        risks.append(ai.get("risk","Low"))
        losses.append(ai.get("expected_loss",row["Value"]*0.03))
        actions.append(ai.get("action","No action"))
        reasons.append(ai.get("reason","No reason"))

    df["Probability"]=probs
    df["Risk"]=risks
    df["Expected_Loss"]=losses
    df["Action"]=actions
    df["Reason"]=reasons

    return df