import streamlit as st
import pandas as pd
import os
import time

from agents.sentry_agent import enrich_data
from agents.risk_agent import process_risk
from agents.ai_agent import ai_chat

st.set_page_config(layout="wide", page_title="SLA Guard")

# ================= CSS =================
st.markdown("""
<style>

/* Background */
.stApp {
    background-color: #f8fafc;
    color: #0f172a;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #0f172a;
}
section[data-testid="stSidebar"] * {
    color: white !important;
}

/* Cards */
.card {
    background: white;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #e2e8f0;
    box-shadow: 0 4px 15px rgba(0,0,0,0.05);
}

/* Inputs */
input, textarea {
    background-color: white !important;
    color: black !important;
}

/* Select */
div[data-baseweb="select"] {
    background-color: white !important;
    color: black !important;
}

/* Dropdown */
div[role="listbox"] {
    color: black !important;
}

/* Labels */
label {
    color: #0f172a !important;
}

/* Buttons */
.stButton>button {
    background: #2563eb;
    color: white;
    border-radius: 8px;
    padding: 10px 16px;
    border: none;
}

/* Headings */
h1, h2, h3 {
    color: #0f172a;
}

</style>
""", unsafe_allow_html=True)

# ================= DB =================
DATA_FILE = "data/user_data.csv"

def load_db():
    if os.path.exists(DATA_FILE):
        return pd.read_csv(DATA_FILE)
    return pd.DataFrame(columns=[
        "Shipment_ID","Origin","Destination","ETA","Value","Priority",
        "Delayed","Actual_Loss"
    ])

def save_db(df):
    os.makedirs("data", exist_ok=True)
    df.to_csv(DATA_FILE, index=False)

df = load_db()

# ================= SIDEBAR =================
st.sidebar.markdown("##  SLA Guard")
menu = st.sidebar.radio("Navigation", ["Dashboard","Add","Upload","Database","AI Chat"])

# ================= HEADER =================
st.markdown("""
<h1>SLA Guard</h1>
<p style='color:#64748b;'>AI-powered logistics optimization dashboard</p>
""", unsafe_allow_html=True)

# ================= METRIC =================
def metric(title, value):
    st.markdown(f"""
    <div class='card'>
        <p style='color:#64748b;font-size:14px;'>{title}</p>
        <h2>{value}</h2>
    </div>
    """, unsafe_allow_html=True)

# ================= DASHBOARD =================
if menu == "Dashboard":

    if df.empty:
        st.warning(" No shipments available. Add data first.")
        st.stop()

    if st.button("Run AI Analysis"):

        with st.spinner(" Running AI..."):
            time.sleep(1)

        df = enrich_data(df)
        df = process_risk(df)

        expected = int(df["Expected_Loss"].sum())
        actual = int(df.get("Actual_Loss", pd.Series([0]*len(df))).sum())

        col1, col2, col3 = st.columns(3)

        with col1:
            metric("Total Shipments", len(df))
        with col2:
            metric("Expected Loss ₹", expected)
        with col3:
            metric("Actual Loss ₹", actual)

        st.markdown("---")

        st.markdown("###  Shipment Analysis")
        st.dataframe(df, use_container_width=True)

        st.markdown("---")

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("###  Risk Probability")
            st.bar_chart(df.set_index("Shipment_ID")["Probability"])

        with col2:
            st.markdown("### Expected Loss")
            st.bar_chart(df.set_index("Shipment_ID")["Expected_Loss"])

# ================= ADD =================
elif menu == "Add":

    st.markdown("###  Add Shipment")

    col1, col2 = st.columns(2)

    with col1:
        origin = st.text_input("Origin", placeholder="Enter origin city")
        destination = st.text_input("Destination", placeholder="Enter destination")

    with col2:
        eta = st.slider("ETA (hours)", 1, 72, 10)
        value = st.number_input("Value (₹)", min_value=1000)

    priority = st.selectbox("Priority", ["High","Medium","Low"])

    if st.button("Add Shipment"):

        if origin and destination:

            new = pd.DataFrame([[f"S{len(df)+1}",origin,destination,eta,value,priority]],
                columns=["Shipment_ID","Origin","Destination","ETA","Value","Priority"])

            df = pd.concat([df,new], ignore_index=True)
            save_db(df)

            st.success(" Shipment added successfully")
            st.toast("Saved ")

        else:
            st.error("Please fill all fields")

# ================= UPLOAD =================
elif menu == "Upload":

    st.markdown("###  Upload CSV")

    file = st.file_uploader("Upload CSV file", type=["csv"])

    if file:

        new_df = pd.read_csv(file)

        df = pd.concat([df,new_df], ignore_index=True)
        df = df.drop_duplicates(subset=["Shipment_ID"])

        save_db(df)

        st.success(f"{len(new_df)} shipments uploaded")
        st.dataframe(new_df)

# ================= DATABASE =================
elif menu == "Database":

    st.markdown("###  Stored Data")

    st.dataframe(df)

    if not df.empty:

        sid = st.selectbox("Select Shipment to Delete", df["Shipment_ID"])

        if st.button("Delete"):
            df = df[df["Shipment_ID"] != sid]
            save_db(df)
            st.success("Deleted successfully")

# ================= CHAT =================
elif menu == "AI Chat":

    st.markdown("###  AI Assistant")

    if "chat" not in st.session_state:
        st.session_state["chat"] = []

    query = st.text_input("Ask something")

    if st.button("Send") and query:

        res = ai_chat(query, df)

        st.session_state["chat"].append(("You", query))
        st.session_state["chat"].append(("AI", res))

    for role, msg in st.session_state["chat"]:
        st.write(f"**{role}:** {msg}")