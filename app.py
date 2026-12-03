import streamlit as st
import sqlite3
import uuid

st.set_page_config(
    page_title="CampusFix",
    page_icon="🏫",
    layout="wide"
)
# CampusFix Custom Styling

st.markdown("""
<style>
/* Main website */
.stApp {
    background-color: #FFF7FA;
    color: #4A3040;
}

/* Main headings */
h1, h2, h3 {
    color: #C44578 !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #F8C8DC;
}

[data-testid="stSidebar"] * {
    color: #54263D !important;
}

/* Buttons */
.stButton > button {
    background-color: #D94F8C;
    color: white !important;
    border: none;
    border-radius: 10px;
    font-weight: bold;
}

/* Button hover */
.stButton > button:hover {
    background-color: #B93670;
    color: white !important;
    border: none;
}

/* Input fields */
.stTextInput input,
.stTextArea textarea,
.stSelectbox div[data-baseweb="select"] {
    background-color: white;
    color: #4A3040;
    border-radius: 8px;
}

/* Metrics */
[data-testid="stMetric"] {
    background-color: #FFE3EE;
    padding: 15px;
    border-radius: 12px;
}

/* Info messages */
[data-testid="stAlert"] {
    border-radius: 10px;
}

/* Divider */
hr {
    border-color: #F2B6CE;
}
/* Make Home page metric text black */
[data-testid="stMetric"] label,
[data-testid="stMetric"] [data-testid="stMetricValue"],
[data-testid="stMetric"] [data-testid="stMetricDelta"] {
    color: #000000 !important;
}

/* Metric box background */
[data-testid="stMetric"] {
    background-color: #FFE3EE;
}
/* Replace green success messages with dark pink */
[data-testid="stAlert"][kind="success"] {
    background-color: #D96B98 !important;
    border: 1px solid #C65383 !important;
}

/* Brown text inside success messages */
[data-testid="stAlert"][kind="success"] *,
[data-testid="stAlert"][kind="success"] p {
    color: #4A251F !important;
}

/* Custom success message */
div[style*="background-color: #d4edda"] {
    background-color: #D96B98 !important;
    color: #4A251F !important;
}
/* CampusFix - Universal notification styling */
[data-testid="stAlert"] {
    background-color: #D96B98 !important;
    border: 1px solid #C65383 !important;
    border-radius: 10px !important;
}

/* Make all notification text black */
[data-testid="stAlert"] *,
[data-testid="stAlert"] p {
    color: #000000 !important;
}

/* Custom green success messages */
div[style*="background-color: #d4edda"] {
    background-color: #D96B98 !important;
    color: #000000 !important;
}

/* Custom notification text */
div[style*="background-color: #d4edda"] * {
    color: #000000 !important;
}
/* All Streamlit notifications */
[data-testid="stAlert"],
[data-testid^="stAlertContent"] {
    background-color: #D96B98 !important;
    color: #000000 !important;
    border-color: #C65383 !important;
}

/* All text inside notifications */
[data-testid="stAlert"] *,
[data-testid^="stAlertContent"] * {
    color: #000000 !important;
}

/* Custom green success boxes */
div[style*="d4edda"] {
    background-color: #D96B98 !important;
    color: #000000 !important;
}

div[style*="d4edda"] * {
    color: #000000 !important;
}
/* Force all notification layers to dark pink */
[data-testid="stAlert"],
[data-testid="stAlert"] > div,
[data-testid="stAlert"] > div > div {
    background: #D96B98 !important;
    color: #000000 !important;
    border-color: #C65383 !important;
}

/* Force notification text to brown-black */
[data-testid="stAlert"] * {
    color: #000000 !important;
}

/* Remove green backgrounds from nested elements */
[data-testid="stAlert"] div {
    background-color: #D96B98 !important;
}
/* Update Status dropdown */
div[data-testid="stSelectbox"] div[data-baseweb="select"] {
    background-color: #000000 !important;
}

div[data-testid="stSelectbox"] div[data-baseweb="select"] * {
    color: #FFFFFF !important;
}
/* Dark Update Status dropdown */
div[data-testid="stSelectbox"]:has(input[aria-label="Update Status"]) {
    background-color: #000000 !important;
}

div[data-testid="stSelectbox"]:has(input[aria-label="Update Status"]) div[data-baseweb="select"] {
    background-color: #000000 !important;
}

div[data-testid="stSelectbox"]:has(input[aria-label="Update Status"]) * {
    color: #FFFFFF !important;
}
/* Submit Complaint form labels */
.stTextInput label,
.stTextArea label,
.stSelectbox label {
    color: #000000 !important;
    font-weight: 600 !important;
}

/* Text typed inside input fields */
.stTextInput input,
.stTextArea textarea,
.stSelectbox div[data-baseweb="select"] {
    color: #000000 !important;
    background-color: #FFFFFF !important;
}

/* Placeholder text */
.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #555555 !important;
}

/* Form field labels and descriptions */
[data-testid="stWidgetLabel"] p {
    color: #000000 !important;
}
</style>
""", unsafe_allow_html=True)

# Database connection
def get_connection():
    return sqlite3.connect("campusfix.db")

# Create database table if it doesn't exist
conn = get_connection()
conn.execute("""
CREATE TABLE IF NOT EXISTS complaints (
    id TEXT PRIMARY KEY,
    name TEXT,
    category TEXT,
    location TEXT,
    description TEXT,
    status TEXT
)
""")
conn.commit()
conn.close()

# Sidebar navigation
st.sidebar.title("🏫 CampusFix")
st.sidebar.caption("Smart Campus Management")

page = st.sidebar.radio(
    "Navigate",
    ["Home", "Submit Complaint", "Track Complaint", "Admin Dashboard"]
)

# Home page
if page == "Home":
    st.title("🏫 Welcome to CampusFix")
    st.subheader("A Smarter Way to Improve Our Campus")

    st.write(
        "CampusFix helps students report campus problems "
        "and allows administrators to manage them efficiently."
    )

    conn = get_connection()
    total = conn.execute(
        "SELECT COUNT(*) FROM complaints"
    ).fetchone()[0]

    pending = conn.execute(
        "SELECT COUNT(*) FROM complaints WHERE status='Pending'"
    ).fetchone()[0]

    resolved = conn.execute(
        "SELECT COUNT(*) FROM complaints WHERE status='Resolved'"
    ).fetchone()[0]

    conn.close()
    in_progress = total - pending - resolved

    st.subheader("📊 Complaint Analytics")

    in_progress = total - pending - resolved

    st.write("🔴 Pending Complaints")
    st.write(f"{pending} complaints")
    st.progress(pending / total if total else 0)

    st.write("🟡 In Progress Complaints")
    st.write(f"{in_progress} complaints")
    st.progress(in_progress / total if total else 0)

    st.write("🟢 Resolved Complaints")
    st.write(f"{resolved} complaints")
    st.progress(resolved / total if total else 0)

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Complaints", total)
    col2.metric("Pending", pending)
    col3.metric("Resolved", resolved)

    st.markdown("""
<div style="
    background-color: #EAF2F8;
    color: #17365D;
    padding: 15px;
    border-radius: 10px;
    font-weight: bold;
">
    Use the sidebar to submit or track a complaint.
</div>
""", unsafe_allow_html=True)

# Submit complaint page
elif page == "Submit Complaint":
    st.title("📝 Submit a Complaint")

    name = st.text_input("Your Name")

    category = st.selectbox(
        "Complaint Category",
        ["Classroom", "Washroom", "Electricity",
         "Water Supply", "Internet", "Other"]
    )

    location = st.text_input("Problem Location")
    description = st.text_area("Describe the Problem")

    
    if st.button("Submit Complaint"):
        if name.strip() and location.strip() and description.strip():
            complaint_id = str(uuid.uuid4())[:8].upper()

            if category in ["Electricity", "Water Supply"]:
                priority = "High"
            elif category in ["Internet", "Washroom"]:
                priority = "Medium"
            else:
                priority = "Low"

            conn = get_connection()
            conn.execute(
                """INSERT INTO complaints
                VALUES (?, ?, ?, ?, ?, ?)""",
                (
                    complaint_id,
                    name,
                    category,
                    location,
                    description,
                    "Pending"
                )
            )
            conn.commit()
            conn.close()

            st.markdown(
                """
                <div style="
                    background-color: #d4edda;
                    color: #155724;
                    padding: 12px;
                    border-radius: 8px;
                    font-weight: bold;
                ">
                    ✅ Complaint submitted successfully!
                </div>
                """,
                unsafe_allow_html=True
            )

            st.code(complaint_id)
            st.write("Save this ID to track your complaint.")
            st.info(f"Complaint Priority: {priority}")

        else:
            st.warning("Please fill in all the details.")


# Track complaint page
elif page == "Track Complaint":
    st.title("🔍 Track Your Complaint")

    track_id = st.text_input("Enter your Complaint ID")

    if st.button("Track Complaint"):
        conn = get_connection()
        result = conn.execute(
            "SELECT * FROM complaints WHERE id = ?",
            (track_id.strip().upper(),)
        ).fetchone()
        conn.close()

        if result:
            st.success("Complaint Found!")
            st.write("Name:", result[1])
            st.write("Category:", result[2])
            st.write("Location:", result[3])
            st.write("Description:", result[4])
            st.write("Status:", result[5])
        else:
            st.error("Complaint ID not found.")

# Admin dashboard page
elif page == "Admin Dashboard":
    st.title("🔐 Admin Dashboard")

    if not st.session_state.get("admin_logged_in", False):
        password = st.text_input("Admin Password", type="password")

        if st.button("Login"):
            if password == st.secrets["admin_password"]:
                st.session_state.admin_logged_in = True
                st.rerun()
            else:
                st.error("Incorrect password!")

    else:
        st.success("Admin Login Successful!")

        if st.button("Logout"):
            st.session_state.admin_logged_in = False
            st.rerun()

        conn = get_connection()
        complaints = conn.execute(
            "SELECT * FROM complaints"
        ).fetchall()

        if complaints:
            for complaint in complaints:
                with st.expander(
                    f"Complaint ID: {complaint[0]}"
                ):
                    st.write("Name:", complaint[1])
                    st.write("Category:", complaint[2])
                    st.write("Location:", complaint[3])
                    st.write("Description:", complaint[4])
                    st.write("Current Status:", complaint[5])

                    options = [
                        "Pending", "In Progress", "Resolved"
                    ]

                    new_status = st.selectbox(
                      "Update Status",
                      options,
                      index=options.index(complaint[5]),
                      key="status_" + complaint[0],
                      help="Select the new complaint status"
                    )

                    if st.button(
                        "Save Status",
                        key="save_" + complaint[0]
                    ):
                        conn.execute(
                            "UPDATE complaints SET status = ? WHERE id = ?",
                            (new_status, complaint[0])
                        )
                        conn.commit()
                        st.success("Status Updated!")
                        st.rerun()
        else:
            st.info("No complaints submitted yet.")

        conn.close()