from pydantic import BaseModel, Field
from datetime import datetime

# DEFINITION: The NormalizedEntity class ensures every piece of data 
# follows a strict structure before it is accepted by the system.
class NormalizedEntity(BaseModel):
    """
    Standardized schema for any entity (Person or Org) processed by the system.
    Using Pydantic provides automatic data type validation.
    """
    uid: str                             # Unique ID (UUID)
    source_system: str                   # Name of the file it came from
    entity_name: str                     # The standardized name
    category: str                        # The entity type (e.g., 'Person')
    confidence_score: float = Field(ge=0, le=1.0)  # Quality check (0.0 to 1.0)
    last_updated: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        # This allows Pydantic to work seamlessly with SQLAlchemy database objects.
        from_attributes = True