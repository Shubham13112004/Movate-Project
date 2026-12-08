import requests
from app.config import settings
from app.rag.knowledge import answer as search_documents

latest_rainfall_analysis: dict | None = None

def _get(url: str):
    response = requests.get(url, timeout=settings.request_timeout)
    response.raise_for_status()
    return response.json()

def get_assessment(assessment_id: int) -> dict:
    """Get a saved assessment and its Java-calculated figures. Requires assessment_id."""
    if assessment_id <= 0: raise ValueError("assessment_id must be positive")
    return _get(f"{settings.spring_api}/assessments/{assessment_id}")

def calculate_rainwater_potential(assessment_id: int) -> dict:
    """Retrieve the actual Java calculation for a saved assessment. Requires assessment_id."""
    record = get_assessment(assessment_id)
    return {"assessment_id":record["id"],"gross_annual_potential_litres":record["grossAnnualLitres"],
        "net_annual_collection_litres":record["netAnnualLitres"],"runoff_coefficient":record["runoffCoefficient"],
        "source":"Spring Boot saved assessment; Java calculation engine"}

def compare_harvesting_solutions(assessment_id: int) -> dict:
    """Compare storage tank, recharge pit and trench for a saved assessment. Requires assessment_id."""
    record = get_assessment(assessment_id)
    body={"assessmentName":record["assessmentName"],"city":record["city"],"roofArea":record["roofArea"],
        "roofType":record["roofType"],"annualRainfall":record["annualRainfall"],"soilType":record["soilType"],
        "openArea":record["openArea"],"waterTableDepth":record["waterTableDepth"],
        "runoffCoefficient":record["runoffCoefficient"],"dailyDemandLitres":record.get("dailyDemandLitres")}
    response=requests.post(f"{settings.spring_api}/assessments/compare",json=body,timeout=settings.request_timeout)
    response.raise_for_status()
    return {"assessment_id":assessment_id,"solutions":response.json()}

def get_rainfall_analysis() -> dict:
    """Return summary of most recent CSV uploaded to this running Python service; no forecast data."""
    if latest_rainfall_analysis is None:
        return {"available":False,"message":"No rainfall CSV has been uploaded in this service session."}
    return {"available":True,"analysis":latest_rainfall_analysis}

def search_water_documents(question: str) -> dict:
    """Search indexed legitimate PDF references and return evidence and source pages."""
    if not isinstance(question, str) or not 2 <= len(question.strip()) <= 2000:
        raise ValueError("question must contain between 2 and 2000 characters")
    return search_documents(question)

ALLOWED_TOOLS=[get_assessment,calculate_rainwater_potential,compare_harvesting_solutions,get_rainfall_analysis,search_water_documents]

TOOL_DECLARATIONS=[
    {"type":"function","name":"get_assessment","description":"Retrieve a saved assessment from the Spring Boot application.","parameters":{"type":"object","properties":{"assessment_id":{"type":"integer","minimum":1}},"required":["assessment_id"]}},
    {"type":"function","name":"calculate_rainwater_potential","description":"Get the deterministic Java calculation for a saved assessment.","parameters":{"type":"object","properties":{"assessment_id":{"type":"integer","minimum":1}},"required":["assessment_id"]}},
    {"type":"function","name":"compare_harvesting_solutions","description":"Compare the three harvesting options for a saved assessment.","parameters":{"type":"object","properties":{"assessment_id":{"type":"integer","minimum":1}},"required":["assessment_id"]}},
    {"type":"function","name":"get_rainfall_analysis","description":"Get the latest uploaded historical CSV summary; returns unavailable when none is uploaded.","parameters":{"type":"object","properties":{}}},
    {"type":"function","name":"search_water_documents","description":"Search indexed water reference PDFs and return relevant evidence with source/page metadata.","parameters":{"type":"object","properties":{"question":{"type":"string","minLength":2,"maxLength":2000}},"required":["question"]}}
]

TOOL_FUNCTIONS={function.__name__:function for function in ALLOWED_TOOLS}
