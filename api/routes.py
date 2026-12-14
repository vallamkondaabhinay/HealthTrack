
import logging
from datetime import datetime
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Path, status
from pydantic import BaseModel, Field, field_validator, ConfigDict
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from database import SessionLocal
from services.symptom_service import SymptomLog


logger = logging.getLogger(__name__)

router = APIRouter(prefix="/symptoms", tags=["Symptoms"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


class SymptomCreate(BaseModel):
    patient_id: str = Field(min_length=1, max_length=50)
    symptom_description: str = Field(min_length=1, max_length=500)
    severity: int = Field(ge=1, le=10)

    @field_validator("patient_id", "symptom_description")
    @classmethod
    def validate_text(cls, value):
        value = value.strip()

        if not value:
            raise ValueError("This field cannot be empty")

        return value


class SymptomResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    patient_id: str
    symptom_description: str
    severity: int
    timestamp: datetime


class SymptomCreateResponse(BaseModel):
    message: str
    symptom: SymptomResponse


@router.post(
    "/",
    response_model=SymptomCreateResponse,
    status_code=status.HTTP_201_CREATED
)
def create_symptom(
    symptom: SymptomCreate,
    db: Session = Depends(get_db)
):
    new_symptom = SymptomLog(
        patient_id=symptom.patient_id,
        symptom_description=symptom.symptom_description,
        severity=symptom.severity
    )

    try:
        db.add(new_symptom)
        db.commit()
        db.refresh(new_symptom)

        return {
            "message": "Symptom recorded successfully",
            "symptom": new_symptom
        }

    except SQLAlchemyError:
        db.rollback()

        logger.exception("Database error while saving symptom")

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to save symptom"
        )


@router.get(
    "/{patient_id}",
    response_model=list[SymptomResponse]
)
def get_patient_symptoms(
    patient_id: Annotated[
        str,
        Path(min_length=1, max_length=50)
    ],
    db: Session = Depends(get_db)
):
    patient_id = patient_id.strip()

    if not patient_id:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Patient ID cannot be empty"
        )

    symptoms = (
        db.query(SymptomLog)
        .filter(SymptomLog.patient_id == patient_id)
        .order_by(
            SymptomLog.timestamp.asc(),
            SymptomLog.id.asc()
        )
        .all()
    )

    return symptoms
