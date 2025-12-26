from fastapi import FastAPI, Depends, UploadFile, File, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func
import uvicorn

# Import our local modules
from .database import engine, get_db, Base, DBEntity
from .models import NormalizedEntity
from .processor import process_raw_file

# Initialize Database Tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="NexusData API", description="AI-Powered Ingestion & Deduplication Engine")

@app.get("/")
def read_root():
    return {"message": "NexusData API is online. Go to /docs for Swagger UI."}

# --- 1. INGESTION ENDPOINT ---
@app.post("/ingest", response_model=list[NormalizedEntity])
async def ingest_data(file: UploadFile = File(...), db: Session = Depends(get_db)):
    """
    Upload CSV, JSON, or TXT. 
    TXT files are processed using spaCy NLP to extract entities.
    """
    try:
        # The processor handles the ML logic
        entities = await process_raw_file(file)
        
        # Save to Database
        for ent in entities:
            db_ent = DBEntity(
                uid=ent.uid,
                source_system=ent.source_system,
                entity_name=ent.entity_name,
                category=ent.category,
                confidence_score=ent.confidence_score
            )
            db.add(db_ent)
        
        db.commit()
        return entities
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))

# --- 2. RETRIEVAL ENDPOINT ---
@app.get("/entities", response_model=list[NormalizedEntity])
def get_all_entities(db: Session = Depends(get_db)):
    """Retrieve all normalized entities from the database."""
    return db.query(DBEntity).all()

# --- 3. SEARCH ENDPOINT ---
@app.get("/entities/search", response_model=list[NormalizedEntity])
def search_entities(name: str, db: Session = Depends(get_db)):
    """Search for entities by name (case-insensitive partial match)."""
    return db.query(DBEntity).filter(DBEntity.entity_name.icontains(name)).all()

# --- 4. DEDUPLICATION ENDPOINT ---
@app.post("/entities/deduplicate")
def deduplicate_entities(db: Session = Depends(get_db)):
    """
    Identifies duplicates by Name/Category.
    Keeps the record with the highest confidence score and deletes the rest.
    Returns a report of what was removed.
    """
    # Find groups that appear more than once
    duplicate_groups = (
        db.query(
            DBEntity.entity_name, 
            DBEntity.category, 
            func.count(DBEntity.uid).label("total_count")
        )
        .group_by(DBEntity.entity_name, DBEntity.category)
        .having(func.count(DBEntity.uid) > 1)
        .all()
    )
    
    report = []
    total_removed = 0
    
    for name, cat, count in duplicate_groups:
        # Get all records for this specific group, best score first
        records = (
            db.query(DBEntity)
            .filter(DBEntity.entity_name == name, DBEntity.category == cat)
            .order_by(DBEntity.confidence_score.desc())
            .all()
        )
        
        # Keep the best one (index 0), delete the others
        to_delete = records[1:]
        for record in to_delete:
            db.delete(record)
            total_removed += 1
            
        report.append({
            "entity": name,
            "category": cat,
            "removed_count": len(to_delete)
        })
            
    db.commit()
    
    return {
        "status": "success",
        "total_removed": total_removed,
        "cleanup_details": report
    }

# --- 5. DELETE ENDPOINT ---
@app.delete("/entities/{uid}")
def delete_entity(uid: str, db: Session = Depends(get_db)):
    """Manually delete a specific record by UID."""
    entity = db.query(DBEntity).filter(DBEntity.uid == uid).first()
    if not entity:
        raise HTTPException(status_code=404, detail="Entity not found")
    db.delete(entity)
    db.commit()
    return {"message": f"Entity {uid} deleted successfully."}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)