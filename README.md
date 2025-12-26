🛡️ NexusData APIAI-Powered Intelligence Ingestion & Entity ResolutionNexusData is a high-performance FastAPI backend designed to transform messy, unstructured text into clean, structured intelligence. It leverages Natural Language Processing (NLP) to automatically identify key people and organizations and includes a built-in Entity Resolution engine to eliminate duplicate data.🚀 Core Features1. AI-Driven Extraction (NLP)Unlike traditional databases that require manual entry, NexusData "reads" raw text files (.txt). Using the spaCy en_core_web_sm model, it automatically extracts:Persons: Identifies human names with high-confidence scoring.Organizations: Detects companies and agencies within the text.Contextual Confidence: Assigns a probabilistic score to every extracted entity based on the model's certainty.2. Smart Deduplication (Entity Resolution)Data is often messy and redundant. Our deduplication engine:Groups entities by name and category.Identifies duplicate records across different files.The "Golden Record" Logic: Automatically preserves the record with the highest confidence score while purging inferior duplicates.Audit Reporting: Returns a detailed JSON report of exactly which entities were cleaned.3. Flexible IngestionHandles both structured and unstructured formats:Structured: .csv, .json (Bulk ingestion)Unstructured: .txt (ML-driven discovery)🛠️ Technology StackFramework: FastAPI (Python)Machine Learning: spaCy (Natural Language Processing)Database: SQLite with SQLAlchemy ORMData Analysis: PandasAPI Documentation: Swagger UI / OpenAPI🚦 Getting Started1. InstallationBash# Clone the repository

git clone https://github.com/your-username/TorchAI-NexusData.git
cd nexus_data

# Install dependencies
pip install -r requirements.txt

python -m spacy download en_core_web_sm

2. Running the ServerBashpython -m app.main

The API will be live at: http://127.0.0.1:8000Interactive

Documentation: http://127.0.0.1:8000/docs📖

API DocumentationMethodEndpointDescriptionPOST/ingestUpload files to extract or

import data.GET/entitiesRetrieve the full list of extracted intelligence.GET/entities/searchQuery specific entities using name-based filtering.POST/entities/deduplicateRun the cleanup engine to resolve duplicates.DELETE/entities/{uid}Manually remove a specific entity record.