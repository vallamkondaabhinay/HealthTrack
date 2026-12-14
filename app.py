
import streamlit as st
import requests
import pandas as pd
import plotly.express as px

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="HealthTrack | Patient Portal",
    page_icon="❤️",
    layout="wide",
    initial_sidebar_state="expanded"
)

API_URL = "http://127.0.0.1:8000"

# Healthcare background photograph
BACKGROUND_IMAGE = (
    "https://www.nhghealth.com.sg/api/image?q=85&url="
    "https%3A%2F%2Fedge.sitecorecloud.io%2Fsynapxeptelb9fd-nhgsitese828-prode8b4-ecd8"
    "%2Fmedia%2FProject%2Fnhg-sites%2Fnhg-official%2FCommon%2FImages"
    "%2F517f6b76e345485dd33ebb07e64ddeb8.jpg%3Fh%3D1760%26iar%3D0%26w%3D2688"
    "&w=3840"
)

# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown(f"""
<style>

/* Main page background */
.stApp {{
    background:
        linear-gradient(
            rgba(239, 247, 255, 0.94),
            rgba(245, 249, 255, 0.97)
        ),
        url("{BACKGROUND_IMAGE}");

    background-size: cover;
    background-position: center;
    background-attachment: fixed;
    color: #183153;
}}

.block-container {{
    padding-top: 1.5rem;
    padding-bottom: 2rem;
    max-width: 1500px;
}}

/* Sidebar */
section[data-testid="stSidebar"] {{
    background: linear-gradient(180deg, #092b4c, #123f68);
}}

section[data-testid="stSidebar"] * {{
    color: #ffffff;
}}

section[data-testid="stSidebar"] .stRadio label {{
    color: white;
    font-weight: 600;
}}

/* Sidebar branding */
.sidebar-brand {{
    text-align: center;
    padding: 12px 0 20px 0;
}}

.sidebar-brand h1 {{
    color: white;
    font-size: 27px;
    font-weight: 800;
}}

.sidebar-brand p {{
    color: #b9d9f5;
    font-size: 11px;
    letter-spacing: 2px;
}}

/* Main hero banner with healthcare photograph */
.app-header {{
    background:
        linear-gradient(
            90deg,
            rgba(5, 39, 73, 0.91),
            rgba(13, 91, 145, 0.67)
        ),
        url("{BACKGROUND_IMAGE}");

    background-size: cover;
    background-position: center 35%;
    padding: 48px 35px;
    border-radius: 18px;
    color: white;
    margin-bottom: 28px;
    box-shadow: 0 8px 25px rgba(15, 55, 90, 0.18);
    min-height: 190px;
    display: flex;
    flex-direction: column;
    justify-content: center;
}}

.app-header h1 {{
    color: white !important;
    font-size: 36px;
    font-weight: 800;
    margin-bottom: 8px;
}}

.app-header p {{
    color: #e5f4ff !important;
    font-size: 16px;
    margin: 0;
}}

/* Section headings */
.section-title {{
    color: #123b60;
    font-size: 23px;
    font-weight: 750;
    margin-bottom: 8px;
}}

/* Dashboard metric cards */
div[data-testid="stMetric"] {{
    background: rgba(255, 255, 255, 0.96);
    padding: 22px;
    border: 1px solid #dce9f7;
    border-radius: 16px;
    box-shadow: 0 5px 18px rgba(26, 68, 110, 0.07);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}}

div[data-testid="stMetric"]:hover {{
    transform: translateY(-3px);
    box-shadow: 0 8px 22px rgba(26, 68, 110, 0.12);
}}

div[data-testid="stMetricLabel"] {{
    color: #52708f;
    font-weight: 600;
}}

div[data-testid="stMetricValue"] {{
    color: #123b60;
    font-weight: 800;
}}

/* Forms */
div[data-testid="stForm"] {{
    background: rgba(255, 255, 255, 0.97);
    padding: 25px;
    border: 1px solid #dce9f7;
    border-radius: 16px;
    box-shadow: 0 5px 18px rgba(26, 68, 110, 0.07);
}}

/* Input fields */
.stTextInput input,
.stTextArea textarea {{
    background-color: #ffffff;
    border: 1px solid #cbdced;
    border-radius: 9px;
    color: #183153;
}}

/* Buttons */
.stButton button,
.stFormSubmitButton button {{
    border-radius: 9px;
    font-weight: 700;
    min-height: 42px;
    transition: all 0.2s ease;
}}

.stFormSubmitButton button {{
    background: linear-gradient(90deg, #0866c6, #168bd2);
    border: none;
}}

.stFormSubmitButton button:hover {{
    background: linear-gradient(90deg, #0755a4, #0879bd);
    border: none;
    transform: translateY(-1px);
}}

/* Data tables */
div[data-testid="stDataFrame"] {{
    background: white;
    border: 1px solid #dce9f7;
    border-radius: 12px;
    overflow: hidden;
}}

/* Chart containers */
div[data-testid="stPlotlyChart"] {{
    background: rgba(255, 255, 255, 0.97);
    padding: 12px;
    border: 1px solid #dce9f7;
    border-radius: 15px;
    box-shadow: 0 5px 18px rgba(26, 68, 110, 0.06);
}}

/* Captions */
.stCaption {{
    color: #68809a;
}}

/* Divider */
hr {{
    border-color: #d9e6f3;
}}

/* Footer */
.footer {{
    text-align: center;
    color: #66809a;
    padding: 25px 0 10px 0;
    font-size: 13px;
}}

</style>
""", unsafe_allow_html=True)


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

with st.sidebar:

    st.markdown("""
    <div class="sidebar-brand">
        <h1>❤️ HealthTrack</h1>
        <p>PATIENT HEALTH PORTAL</p>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("### Navigation")

    page = st.radio(
        "Navigate",
        [
            "Dashboard",
            "Symptom History",
            "Analytics"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("### 👤 Patient Information")

    patient_id = st.text_input(
        "Patient ID",
        value="P001",
        max_chars=50
    ).strip()

    st.divider()

    st.markdown("""
    <div style="text-align:center; padding:20px 5px;">
        <div style="font-size:35px;">💙</div>
        <b>HealthTrack</b>
        <p style="font-size:12px; color:#c4dcef;">
            Patient Health Monitoring System<br>
            Version 1.0
        </p>
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# PATIENT VALIDATION
# ==========================================

if not patient_id:
    st.warning("Please enter a valid Patient ID in the sidebar.")
    st.stop()


# ==========================================
# FETCH PATIENT HISTORY
# ==========================================

def get_patient_symptoms():

    try:

        response = requests.get(
            f"{API_URL}/symptoms/{patient_id}",
            timeout=10
        )

        response.raise_for_status()

        symptoms = response.json()

        if not isinstance(symptoms, list):
            return None, "Invalid response received from the API server."

        df = pd.DataFrame(symptoms)

        if not df.empty:

            df["timestamp"] = pd.to_datetime(
                df["timestamp"],
                utc=True
            )

            df = df.sort_values(
                "timestamp",
                ascending=True
            ).reset_index(drop=True)

        return df, None

    except requests.exceptions.ConnectionError:

        return None, (
            "Unable to connect to the API server. "
            "Please check whether FastAPI is running."
        )

    except requests.exceptions.Timeout:

        return None, "The request timed out. Please try again."

    except requests.exceptions.RequestException as error:

        return None, f"Unable to retrieve patient records: {error}"

    except (ValueError, KeyError, TypeError) as error:

        return None, f"Unable to process the server response: {error}"


df, fetch_error = get_patient_symptoms()


# ==========================================
# COMMON HEADER
# ==========================================

st.markdown("""
<div class="app-header">
    <h1>Patient Health Portal</h1>
    <p>
        Monitor symptoms, track severity and review your health history.
    </p>
</div>
""", unsafe_allow_html=True)


# ==========================================
# HANDLE API ERRORS
# ==========================================

if fetch_error:
    st.error(fetch_error)
    st.stop()

if df is None:
    st.error("Unable to load patient records.")
    st.stop()


# ==========================================
# COMMON SUMMARY METRICS
# ==========================================

total_records = len(df)

if total_records > 0:
    average_severity = df["severity"].mean()
    latest_severity = df.iloc[-1]["severity"]
else:
    average_severity = 0
    latest_severity = 0


# ==========================================
# DASHBOARD PAGE
# ==========================================

if page == "Dashboard":

    st.markdown(
        '<div class="section-title">📊 Dashboard Overview</div>',
        unsafe_allow_html=True
    )

    st.write(
        f"Welcome to HealthTrack. "
        f"Here is the health overview for patient **{patient_id}**."
    )

    # Summary metric cards

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "📋 Total Symptom Records",
        total_records,
        help="Total number of recorded symptoms."
    )

    col2.metric(
        "📈 Average Severity",
        f"{average_severity:.1f}/10",
        help="Average severity across all records."
    )

    col3.metric(
        "❤️ Latest Severity",
        f"{latest_severity}/10",
        help="Severity of the latest recorded symptom."
    )

    st.divider()

    # Symptom entry form

    st.markdown(
        '<div class="section-title">🩺 Record a New Symptom</div>',
        unsafe_allow_html=True
    )

    st.caption(
        "Enter your symptom details below to add a new health record."
    )

    with st.form("symptom_form", clear_on_submit=True):

        symptom_description = st.text_area(
            "Symptom Description",
            placeholder="Example: Headache, fever, cough, body pain...",
            height=110,
            max_chars=500
        )

        severity = st.slider(
            "Symptom Severity",
            min_value=1,
            max_value=10,
            value=5,
            help="1 = Very mild, 10 = Extremely severe"
        )

        st.caption(f"Selected severity: {severity}/10")

        submitted = st.form_submit_button(
            "💾 Save Symptom Record",
            type="primary",
            use_container_width=True
        )

        if submitted:

            if not symptom_description.strip():

                st.error("Please enter at least one symptom")

            else:

                payload = {
                    "patient_id": patient_id,
                    "symptom_description": symptom_description.strip(),
                    "severity": severity
                }

                try:

                    response = requests.post(
                        f"{API_URL}/symptoms/",
                        json=payload,
                        timeout=10
                    )

                    if response.status_code == 201:

                        st.session_state["success_message"] = (
                            "Symptom recorded successfully!"
                        )

                        st.rerun()

                    else:

                        try:

                            error_data = response.json()

                            detail = error_data.get(
                                "detail",
                                "Unknown server error"
                            )

                        except ValueError:

                            detail = "Server returned an invalid response."

                        st.error(f"Submission failed: {detail}")

                except requests.exceptions.ConnectionError:

                    st.error(
                        "Unable to connect to the server. "
                        "Please check whether the API is running."
                    )

                except requests.exceptions.Timeout:

                    st.error("Request timed out. Please try again.")

                except requests.exceptions.RequestException as error:

                    st.error(f"Network error: {error}")

    # Success message

    if "success_message" in st.session_state:

        st.success(st.session_state["success_message"])

        del st.session_state["success_message"]

    st.divider()

    # Recent records

    st.markdown("### 📝 Recent Symptom Records")

    if not df.empty:

        recent_df = df.tail(5).copy()

        recent_df["timestamp"] = (
            recent_df["timestamp"]
            .dt.strftime("%d %b %Y, %I:%M %p UTC")
        )

        recent_df = recent_df[
            [
                "symptom_description",
                "severity",
                "timestamp"
            ]
        ]

        recent_df.columns = [
            "Symptom",
            "Severity",
            "Recorded At"
        ]

        st.dataframe(
            recent_df,
            use_container_width=True,
            hide_index=True
        )

        st.caption(
            "Showing the latest five records. "
            "Open Symptom History to view all records."
        )

    else:

        st.info(
            "No symptom records yet. Submit your first symptom above."
        )


# ==========================================
# SYMPTOM HISTORY PAGE
# ==========================================

elif page == "Symptom History":

    st.markdown(
        '<div class="section-title">📋 Symptom History</div>',
        unsafe_allow_html=True
    )

    st.write(
        f"Complete symptom history for patient **{patient_id}**."
    )

    st.metric(
        "Total Records",
        total_records
    )

    if not df.empty:

        history_df = df[
            [
                "id",
                "symptom_description",
                "severity",
                "timestamp"
            ]
        ].copy()

        history_df["timestamp"] = (
            history_df["timestamp"]
            .dt.strftime("%d %b %Y, %I:%M:%S %p UTC")
        )

        history_df.columns = [
            "Record ID",
            "Symptom Description",
            "Severity",
            "Recorded At"
        ]

        st.dataframe(
            history_df,
            use_container_width=True,
            hide_index=True,
            column_config={
                "Severity": st.column_config.ProgressColumn(
                    "Severity (1–10)",
                    min_value=1,
                    max_value=10,
                    format="%d/10"
                )
            }
        )

        st.caption(
            "Records are displayed from oldest to newest. "
            "The latest entry appears at the bottom."
        )

    else:

        st.info("No symptom records found for this patient.")


# ==========================================
# ANALYTICS PAGE
# ==========================================

elif page == "Analytics":

    st.markdown(
        '<div class="section-title">📈 Health Analytics</div>',
        unsafe_allow_html=True
    )

    st.write(
        f"Symptom severity analysis for patient **{patient_id}**."
    )

    col1, col2 = st.columns(2)

    col1.metric(
        "Average Severity",
        f"{average_severity:.1f}/10"
    )

    col2.metric(
        "Total Records",
        total_records
    )

    st.divider()

    st.markdown("### 30-Day Symptom Severity Trend")

    st.caption(
        "Average daily symptom severity over the last 30 days."
    )

    if not df.empty:

        now = pd.Timestamp.now(tz="UTC")

        last_30_days = now - pd.Timedelta(days=30)

        recent_df = df[
            df["timestamp"] >= last_30_days
        ].copy()

        if not recent_df.empty:

            recent_df["date"] = (
                recent_df["timestamp"].dt.date
            )

            daily_average = (
                recent_df.groupby("date")["severity"]
                .mean()
                .reset_index()
            )

            fig = px.line(
                daily_average,
                x="date",
                y="severity",
                markers=True,
                labels={
                    "date": "Date",
                    "severity": "Average Severity"
                },
                title="Daily Average Symptom Severity"
            )

            fig.update_traces(
                line=dict(
                    width=3,
                    color="#0879c9"
                ),
                marker=dict(
                    size=9,
                    color="#08a6a6"
                )
            )

            fig.update_yaxes(
                range=[0, 10],
                dtick=1,
                gridcolor="#e5edf5"
            )

            fig.update_layout(
                height=420,
                plot_bgcolor="white",
                paper_bgcolor="white",
                font=dict(
                    color="#183153"
                ),
                margin=dict(
                    l=20,
                    r=20,
                    t=50,
                    b=20
                ),
                hovermode="x unified"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:

            st.info(
                "No symptom records available for the last 30 days."
            )

    else:

        st.info(
            "Add symptom records to view health analytics."
        )


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown("""
<div class="footer">
    ❤️ HealthTrack | Patient Symptom Tracking System
    <br>
    Built with Streamlit, FastAPI and SQLite
</div>
""", unsafe_allow_html=True)
