import streamlit as st
from sqlalchemy import create_engine, text
from datetime import datetime

# ==========================
# 🔌 DATABASE CONFIG
# ==========================
POSTGRES_CONN = "postgresql+psycopg2://postgres:postgres@192.168.10.160:5432/BFCOREDB"
TABLE_NAME = "bf_cast_details"

engine = create_engine(POSTGRES_CONN)


# ==========================
# 🚀 Insert Data Function
# ==========================
def insert_cast_details(data):
    query = f"""
        INSERT INTO {TABLE_NAME} (
            furnace_no, cast_no, cast_house_no, dry_flag,
            tap_open_datetime, tap_close_datetime,
            open_load, torpedo_ladle_tlc, total_weight_tonnes,
            disp_sms2_ladle, disp_sms2_tlc, disp_pcm,
            disp_sms1_ladle, ch_sgp, slag_ladle
        )
        VALUES (
            :furnace_no, :cast_no, :cast_house_no, :dry_flag,
            :tap_open_datetime, :tap_close_datetime,
            :open_load, :torpedo_ladle_tlc, :total_weight_tonnes,
            :disp_sms2_ladle, :disp_sms2_tlc, :disp_pcm,
            :disp_sms1_ladle, :ch_sgp, :slag_ladle
        )
        RETURNING s_no;
    """

    with engine.begin() as conn:
        result = conn.execute(text(query), data)
        return result.scalar()


# ==========================
# 🖥️ STREAMLIT UI
# ==========================
st.set_page_config(page_title="BF Cast Entry Form", layout="centered")
st.title("📝 BF Cast Details – Data Entry Form")

st.info("Fill the form below to insert a new cast record into the BF database.")

# ==========================
# 📄 FORM UI
# ==========================
with st.form("cast_form"):

    st.subheader("🔧 Basic Details")
    furnace_no = st.number_input("Furnace No", min_value=0)
    cast_no = st.number_input("Cast No (Unique)", min_value=0)
    cast_house_no = st.number_input("Cast House No", min_value=0)

    dry_flag = st.selectbox("Dry Flag", ["", "Y", "N"])

    st.subheader("⏱️ Timestamps")
    tap_open_datetime = st.datetime_input("Tap Open Date-Time", value=None)
    tap_close_datetime = st.datetime_input("Tap Close Date-Time", value=None)

    st.subheader("⚙️ Load & Weights")
    open_load = st.number_input("Open Ladle Load", min_value=0)
    torpedo_ladle_tlc = st.number_input("Torpedo Ladle TLC", min_value=0)
    total_weight_tonnes = st.number_input("Total Weight (Tonnes)", min_value=0.0, format="%.2f")

    st.subheader("🏭 Dispatch Details")
    disp_sms2_ladle = st.number_input("SMS2 Ladle", min_value=0)
    disp_sms2_tlc = st.number_input("SMS2 TLC", min_value=0)
    disp_pcm = st.number_input("PCM", min_value=0)
    disp_sms1_ladle = st.number_input("SMS1 Ladle", min_value=0)

    ch_sgp = st.selectbox("CH / SGP", ["", "C", "S"])
    slag_ladle = st.number_input("Slag Ladle", min_value=0)

    submit = st.form_submit_button("💾 Submit Record")


# ==========================
# 🚀 FORM SUBMISSION
# ==========================
if submit:
    data = {
        "furnace_no": furnace_no,
        "cast_no": cast_no,
        "cast_house_no": cast_house_no,
        "dry_flag": dry_flag if dry_flag else None,
        "tap_open_datetime": tap_open_datetime,
        "tap_close_datetime": tap_close_datetime,
        "open_load": open_load,
        "torpedo_ladle_tlc": torpedo_ladle_tlc,
        "total_weight_tonnes": total_weight_tonnes,
        "disp_sms2_ladle": disp_sms2_ladle,
        "disp_sms2_tlc": disp_sms2_tlc,
        "disp_pcm": disp_pcm,
        "disp_sms1_ladle": disp_sms1_ladle,
        "ch_sgp": ch_sgp if ch_sgp else None,
        "slag_ladle": slag_ladle
    }

    try:
        inserted_id = insert_cast_details(data)
        st.success(f"🎉 Record inserted successfully! New S.No = {inserted_id}")
    except Exception as e:
        st.error(f"❌ Failed to insert record: {e}")
