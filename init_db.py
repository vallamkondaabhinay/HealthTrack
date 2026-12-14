
from database import Base, engine
from services.symptom_service import SymptomLog

# Create all database tables
Base.metadata.create_all(bind=engine)

print("HealthTrack database initialized successfully!")
