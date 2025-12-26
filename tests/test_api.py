import requests
import json

BASE_URL = "http://127.0.0.1:8000"

def test_ml_extraction():
    """
    TEST: Uploads a raw .txt file to see the ML model extract entities.
    """
    print("\n--- Testing ML/AI Extraction (Unstructured Text) ---")
    
    # Raw text containing names and organizations
    raw_text = "Steve Jobs founded Apple in California. Later, Satya Nadella became the CEO of Microsoft."
    
    # Prepare the text as a file upload
    files = {'file': ('news.txt', raw_text, 'text/plain')}
    
    try:
        response = requests.post(f"{BASE_URL}/ingest", files=files)
        
        if response.status_code == 200:
            results = response.json()
            print(f"Success! AI found {len(results)} entities:")
            for entity in results:
                print(f" - [{entity['category']}] {entity['entity_name']} (Confidence: {entity['confidence_score']})")
        else:
            print(f"Failed: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"Connection Error: {e}")

def run_all_tests():
    # 1. Test the standard JSON ingestion we did before
    # (Assuming you kept the previous test_ingestion code)
    
    # 2. Test the new ML capability
    test_ml_extraction()

if __name__ == "__main__":
    run_all_tests()