import pandas as pd
import json
import io
import uuid
import spacy
from .models import NormalizedEntity

# Load the model once at the start
nlp = spacy.load("en_core_web_sm")

async def process_raw_file(upload_file) -> list[NormalizedEntity]:
    contents = await upload_file.read()
    filename = upload_file.filename
    results = []

    # OPTION A: Structured Data
    if filename.endswith(('.csv', '.json')):
        if filename.endswith('.csv'):
            df = pd.read_csv(io.BytesIO(contents))
        else:
            df = pd.DataFrame(json.loads(contents))

        for _, row in df.iterrows():
            results.append(NormalizedEntity(
                uid=str(uuid.uuid4()),
                source_system=filename,
                entity_name=row.get('name') or row.get('full_name') or "Unknown",
                category=row.get('type') or "N/A",
                confidence_score=row.get('score', 0.85)
            ))

    # OPTION B: Unstructured Data (The AI Part)
    elif filename.endswith('.txt'):
        text_data = contents.decode("utf-8")
        doc = nlp(text_data)

        # IMPORTANT: This 'for' loop MUST stay inside this 'elif' block
        for ent in doc.ents:
            if ent.label_ in ["PERSON", "ORG"]:
                base_score = 0.95 if ent.label_ == "PERSON" else 0.85
                
                results.append(NormalizedEntity(
                    uid=str(uuid.uuid4()),
                    source_system=f"ML_Extraction: {filename}",
                    entity_name=ent.text,
                    category="Person" if ent.label_ == "PERSON" else "Organization",
                    confidence_score=base_score
                ))
    else:
        # This handles files that are neither CSV, JSON, nor TXT
        raise ValueError("Unsupported file format.")

    return results