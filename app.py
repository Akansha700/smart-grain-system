import streamlit as st
import pandas as pd

from ml_model import AIModels
from blockchain import Blockchain
from advisor import recommend, best
from redistribution import redistribute
from storage import save, load

# ---------------- INIT ----------------
ai = AIModels()

if "bc" not in st.session_state:
    st.session_state.bc = Blockchain()

bc = st.session_state.bc

st.set_page_config(page_title="Smart Grain System", layout="wide")

# UI Styling
st.markdown("""
<style>
.stButton>button {
    background-color: #4CAF50;
    color: white;
}
</style>
""", unsafe_allow_html=True)

st.title("🌾 Smart Grain Distribution System (AI + Blockchain)")

menu = st.sidebar.selectbox("Menu",
["Dashboard","Farmer Advisory","Grain Analysis","Redistribution","Distributor","Consumer","Blockchain"])

# ---------------- DASHBOARD ----------------
if menu=="Dashboard":
    st.header("📊 System Overview")

    records = load()

    if len(records)==0:
        st.info("No data available yet")
    else:
        df = pd.DataFrame(records)

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Transactions", len(df))
        col2.metric("Avg Price", int(df["price"].mean()))
        col3.metric("Wastage Alerts", df["wastage"].sum())

        st.subheader("📈 Price Trend")
        st.line_chart(df["price"])

        st.subheader("📊 Quality Distribution")
        st.bar_chart(df["quality"].value_counts())

# ---------------- FARMER ADVISORY ----------------
elif menu=="Farmer Advisory":
    st.header("🌱 Smart Crop Recommendation System")

    season = st.selectbox("Season",["Winter","Summer","Monsoon"])
    region = st.selectbox("Region",["North","East","West","Central","South"])
    weather = st.selectbox("Weather",["Normal","Rainy","Dry"])

    # Weather intelligence
    if weather=="Rainy":
        st.info("🌧️ Recommended: Rice, Cotton")
    elif weather=="Dry":
        st.warning("🌞 Recommended: Bajra, Maize")

    if st.button("Recommend Crop"):

        df = recommend(season, region)

        st.subheader("📋 Available Crops")
        st.dataframe(df)

        best_crop = best(season, region)

        st.subheader("🌟 Best Choice")

        st.success(f"🌱 Crop: {best_crop['crop']}")
        st.write(f"💰 Expected Profit: ₹{best_crop['profit']}")
        st.write(f"📍 Best Market: {best_crop['market']}")
        st.write(f"📅 Season: {best_crop['season']}")

        # Smart explanation
        st.info("This recommendation is based on profit, yield, and demand.")

# ---------------- GRAIN ANALYSIS ----------------
elif menu=="Grain Analysis":
    st.header("🔬 AI Grain Analysis")

    m = st.slider("Moisture",5,25)
    w = st.slider("Weight",30,60)
    i = st.slider("Impurity",0,10)
    days = st.slider("Storage Days",1,60)

    if st.button("Analyze Grain"):
        q,p,wr = ai.predict_all(m,w,i,days)

        st.success(f"Quality: {q}")
        st.info(f"Predicted Price: ₹{p}")

        # Alerts
        if p > 2200:
            st.success("🔥 High price → Sell now")
        if m > 18:
            st.error("⚠️ High moisture → spoilage risk")
        if i > 5:
            st.warning("⚠️ High impurity")

        # Decision Engine
        st.subheader("🧠 Final Recommendation")

        if q=="Good" and p>2200:
            st.success("✅ Sell immediately at premium market")
        elif wr==1:
            st.error("⚠️ Redistribute immediately to avoid loss")
        elif q=="Moderate":
            st.warning("⚖️ Improve quality or wait")
        else:
            st.error("❌ Do not sell")

        if wr==1:
            st.error("⚠️ High wastage risk detected")

        if q!="Bad":
            record={"quality":q,"price":p,"wastage":wr}
            bc.add(record)
            save(record)

# ---------------- REDISTRIBUTION ----------------
elif menu=="Redistribution":
    st.header("🔄 Surplus Redistribution")

    plans = redistribute()

    if len(plans)==0:
        st.success("No redistribution required")
    else:
        for p in plans:
            st.write(f"➡️ Move {p['qty']} units from {p['from']} → {p['to']}")

# ---------------- DISTRIBUTOR ----------------
elif menu=="Distributor":
    st.header("📦 Transaction Records")

    data = load()
    df = pd.DataFrame(data)

    st.dataframe(df)

    csv = df.to_csv(index=False).encode('utf-8')

    st.download_button(
        label="📥 Download Records",
        data=csv,
        file_name="records.csv",
        mime="text/csv"
    )

# ---------------- CONSUMER ----------------
elif menu=="Consumer":
    st.header("🛒 Product Verification")

    data = bc.view()
    df = pd.DataFrame(data)

    search = st.text_input("🔍 Search records")

    if search:
        df = df[df.astype(str).apply(lambda row: row.str.contains(search).any(), axis=1)]

    st.dataframe(df)

# ---------------- BLOCKCHAIN ----------------
elif menu=="Blockchain":
    st.header("🔗 Blockchain Ledger")

    st.dataframe(pd.DataFrame(bc.view()))