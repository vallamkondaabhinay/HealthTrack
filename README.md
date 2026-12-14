# ❤️ HealthTrack – Patient Symptom Tracking Application

HealthTrack is a patient symptom tracking application that allows users to record, monitor, and review symptoms over time. It provides a REST API, an interactive patient dashboard, symptom history, and severity trend visualization.

## 🚀 Features

### 1. Symptom Management
- Record patient ID and symptom description.
- Rate symptom severity from 1 to 10.
- Automatically generate UTC timestamps.
- Store symptom records in an SQLite database.
- Retrieve patient-specific symptom history.

### 2. REST API
- Create symptom records using FastAPI.
- Retrieve symptom records for a specific patient.
- Validate patient IDs and symptom descriptions.
- Enforce severity values between 1 and 10.
- Return records in ascending timestamp order.
- Handle database errors with rollback and appropriate HTTP responses.

### 3. Patient Dashboard
- Interactive Streamlit interface.
- Symptom submission form.
- Patient symptom history table.
- Total symptom record count.
- Average symptom severity.
- Latest symptom severity.
- Network and server error feedback.

### 4. Data Visualization
- Line chart showing average daily symptom severity.
- Visualization of symptom trends over the last 30 days.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| FastAPI | REST API |
| Streamlit | Frontend dashboard |
| SQLite | Database |
| SQLAlchemy | Database ORM |
| Pandas | Data processing |
| Plotly | Data visualization |
| Pytest | Automated testing |
| HTTPX | API testing |
| Git & GitHub | Version control |

## 📁 Project Structure

```text
HealthTrack/
├── api/
│   ├── __init__.py
│   └── routes.py
├── services/
│   ├── __init__.py
│   └── symptom_service.py
├── tests/
│   └── test_symptoms.py
├── data/
├── app.py
├── api_server.py
├── database.py
├── init_db.py
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

### Prerequisites
- Python 3.10 or higher
- pip
- Git

### 1. Clone the repository

```bash
git clone https://github.com/vallamkondaabhinay/HealthTrack.git
cd HealthTrack
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Initialize the database

```bash
python init_db.py
```

This creates the SQLite database and required tables. The database file is generated locally and is not committed to Git.

### 5. Start the FastAPI backend

```bash
uvicorn api_server:app --reload --port 8000
```

API documentation:

http://127.0.0.1:8000/docs

### 6. Start the Streamlit frontend

Open a second terminal, activate the virtual environment, and run:

```bash
streamlit run app.py
```

Open the application:

http://localhost:8501

## 🔗 API Documentation

### POST /symptoms/

Creates a new symptom record.

**Example request:**

```json
{
  "patient_id": "P001",
  "symptom_description": "Headache",
  "severity": 7
}
```

**Successful response (201 Created):**

```json
{
  "message": "Symptom recorded successfully",
  "symptom": {
    "id": 1,
    "patient_id": "P001",
    "symptom_description": "Headache",
    "severity": 7,
    "timestamp": "2026-12-14T07:01:51+00:00"
  }
}
```

**Validation rules:**
- Patient ID must not be empty.
- Symptom description must not be empty.
- Severity must be an integer between 1 and 10.

Invalid input returns a validation error (HTTP 422). Database failures return HTTP 500 with a safe error message.

### GET /symptoms/{patient_id}

Retrieves symptom records for a particular patient.

**Example:**

```text
GET /symptoms/P001
```

Records are returned in ascending timestamp order. Records belonging to other patients are not included.

## 🧪 Automated Testing

The project uses Pytest and FastAPI TestClient to test API behavior with an isolated in-memory SQLite database.

Run the tests:

```bash
python -m pytest tests/test_symptoms.py -v
```

### Test coverage

1. Successful symptom creation.
2. Empty symptom description validation.
3. Whitespace-only symptom description validation.
4. Severity above the permitted range.
5. Severity below the permitted range.
6. Missing required fields.
7. Retrieving patient symptom records.
8. Patient record isolation.
9. Creating five records with unique timestamps.
10. Ascending timestamp ordering.
11. Empty patient ID validation.
12. Patient ID length validation.
13. Database failure handling, including HTTP 500 response.

**Latest verified test result: 13 passed.**

Tests use an isolated in-memory SQLite database to avoid modifying the application's actual symptom records during testing.

## 🏗️ Key Design Decisions

1. **SQLite:** A lightweight database that does not require a separate database server.
2. **SQLAlchemy:** ORM-based database model and session management.
3. **FastAPI:** Structured REST endpoints with request validation.
4. **UTC timestamps:** Consistent timestamp storage and retrieval.
5. **Streamlit:** Interactive frontend with separate dashboard, history, and analytics pages.
6. **Pandas and Plotly:** Data processing and symptom severity visualization.
7. **Separation of concerns:** Frontend, API routes, database configuration, and data models are maintained in separate modules.
8. **Frontend-backend communication:** Streamlit sends HTTP requests to FastAPI endpoints using the Requests library. The API processes requests and interacts with the SQLite database.

## 🤖 AI Usage Disclosure

AI tools were used as development assistance during this project.

**ChatGPT assisted with:**
- Python code suggestions and implementation guidance.
- SQLAlchemy database model design.
- Streamlit dashboard development.
- Debugging and automated test development.
- README preparation.

**Developer verification:**
- Reviewed and executed the application code locally.
- Initialized and verified the SQLite database.
- Tested API behavior using FastAPI documentation.
- Executed automated tests using Pytest.
- Reviewed and corrected implementation issues.

AI assistance was used as a development aid. The application was run and tested locally before submission.

## 🔮 Future Improvements

- Patient authentication and authorization.
- Multiple patient profiles.
- More detailed symptom analytics.
- Exportable patient reports.
- Healthcare provider dashboard.
- Additional automated test coverage.

## 🎥 Application Demo

The narrated screen-share demonstration covers the requirements provided in the assessment.

  ### Must Have Requirements
- Demonstrate the symptom data model containing patient ID, symptom description, severity (1–10), and timestamp.
- Show that at least five symptom records can be stored and retrieved for one patient with unique timestamps.
- Demonstrate the POST API endpoint for submitting symptom records.
- Show input validation for empty symptom descriptions and invalid severity values.
- Demonstrate successful API responses and appropriate error responses.
- Demonstrate the GET API endpoint retrieving patient-specific symptom records in ascending timestamp order.

   ### Should Have Requirements
- Demonstrate the frontend symptom submission form.
- Display symptom records in a table, with the latest entries at the bottom.
- Demonstrate user feedback for network and server errors.

    ### Could Have Requirements
- Demonstrate the line chart displaying average symptom severity over the last 30 days.

    ### Additional Technical Walkthrough
- Explain the application architecture: Streamlit, FastAPI, SQLAlchemy, and SQLite.
- Walk through the main API, database, and frontend implementation.
- Demonstrate automated tests and their results.

## 🎥 Demo Video

### Screen-share Demonstration (10 Minutes)

[Watch HealthTrack Screen-share Demo](https://drive.google.com/file/d/1_HwPUqM_qUCdRFMXjIcLEbbDIIKfWQk1/view?usp=sharing)


## 📌 Project Information

**Project:** HealthTrack – Patient Symptom Tracking Application

**Developer:** Abhinay Vallamkonda

**Version:** 1.0.0
