
from datetime import datetime, timedelta, timezone
from unittest.mock import patch

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from api_server import app
from database import Base
from api.routes import get_db
from services.symptom_service import SymptomLog


# Create an isolated in-memory test database
test_engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool
)

TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=test_engine
)


# Override the application's database dependency
def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)


# Reset database before every test
def setup_function():
    Base.metadata.drop_all(bind=test_engine)
    Base.metadata.create_all(bind=test_engine)


# Clean up after all tests
def teardown_module():
    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=test_engine)


# 1. Test successful symptom creation
def test_create_symptom():
    response = client.post(
        "/symptoms/",
        json={
            "patient_id": "P001",
            "symptom_description": "Headache",
            "severity": 7
        }
    )

    assert response.status_code == 201
    assert response.json()["message"] == "Symptom recorded successfully"
    assert response.json()["symptom"]["patient_id"] == "P001"
    assert response.json()["symptom"]["severity"] == 7


# 2. Test empty symptom rejection
def test_empty_symptom_rejected():
    response = client.post(
        "/symptoms/",
        json={
            "patient_id": "P001",
            "symptom_description": "",
            "severity": 5
        }
    )

    assert response.status_code == 422


# 3. Test whitespace-only symptom rejection
def test_whitespace_symptom_rejected():
    response = client.post(
        "/symptoms/",
        json={
            "patient_id": "P001",
            "symptom_description": "   ",
            "severity": 5
        }
    )

    assert response.status_code == 422


# 4. Test severity above maximum
def test_invalid_severity_rejected():
    response = client.post(
        "/symptoms/",
        json={
            "patient_id": "P001",
            "symptom_description": "Fever",
            "severity": 11
        }
    )

    assert response.status_code == 422


# 5. Test severity below minimum
def test_severity_below_minimum_rejected():
    response = client.post(
        "/symptoms/",
        json={
            "patient_id": "P001",
            "symptom_description": "Fever",
            "severity": 0
        }
    )

    assert response.status_code == 422


# 6. Test missing required field
def test_missing_required_field_rejected():
    response = client.post(
        "/symptoms/",
        json={
            "patient_id": "P001",
            "severity": 5
        }
    )

    assert response.status_code == 422


# 7. Test retrieving patient symptoms
def test_get_patient_symptoms():
    for symptom in ["Headache", "Fever", "Cough"]:
        client.post(
            "/symptoms/",
            json={
                "patient_id": "P001",
                "symptom_description": symptom,
                "severity": 5
            }
        )

    response = client.get("/symptoms/P001")

    assert response.status_code == 200
    assert len(response.json()) == 3


# 8. Test patient record isolation
def test_patient_records_are_isolated():
    for patient_id, description in [
        ("P001", "Headache"),
        ("P002", "Fever")
    ]:
        client.post(
            "/symptoms/",
            json={
                "patient_id": patient_id,
                "symptom_description": description,
                "severity": 5
            }
        )

    response = client.get("/symptoms/P001")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["patient_id"] == "P001"


# 9. Test five records have unique timestamps
def test_five_records_have_unique_timestamps():
    for i in range(5):
        client.post(
            "/symptoms/",
            json={
                "patient_id": "P001",
                "symptom_description": f"Symptom {i + 1}",
                "severity": 5
            }
        )

    response = client.get("/symptoms/P001")
    records = response.json()

    timestamps = [record["timestamp"] for record in records]

    assert len(records) == 5
    assert len(set(timestamps)) == 5


# 10. Test chronological sorting
def test_symptoms_sorted_by_timestamp():
    db = TestingSessionLocal()

    try:
        now = datetime.now(timezone.utc)

        for description, days_ago in [
            ("Headache", 1),
            ("Fever", 3),
            ("Cough", 2)
        ]:
            db.add(
                SymptomLog(
                    patient_id="P001",
                    symptom_description=description,
                    severity=5,
                    timestamp=now - timedelta(days=days_ago)
                )
            )

        db.commit()

    finally:
        db.close()

    response = client.get("/symptoms/P001")
    records = response.json()

    timestamps = [record["timestamp"] for record in records]

    assert response.status_code == 200
    assert timestamps == sorted(timestamps)


# 11. Test empty patient ID rejection
def test_get_patient_symptoms_rejects_empty_patient_id():
    response = client.get("/symptoms/%20")

    assert response.status_code == 422
    assert response.json()["detail"] == "Patient ID cannot be empty"


# 12. Test patient ID exceeding maximum length
def test_get_patient_symptoms_rejects_long_patient_id():
    response = client.get(f"/symptoms/{'A' * 51}")

    assert response.status_code == 422


# 13. Test database failure handling

def test_database_failure_returns_500():
    with patch(
        "tests.test_symptoms.TestingSessionLocal"
    ) as mock_session_local:

        mock_db = mock_session_local.return_value

        mock_db.commit.side_effect = SQLAlchemyError(
            "Simulated database failure"
        )

        response = client.post(
            "/symptoms/",
            json={
                "patient_id": "P001",
                "symptom_description": "Headache",
                "severity": 7
            }
        )

        assert response.status_code == 500

        assert response.json()["detail"] == (
            "Failed to save symptom"
        )

        mock_db.rollback.assert_called_once()
        mock_db.close.assert_called_once()

