from pydantic import BaseModel, Field

class ChatRequest(BaseModel):
    question: str = Field(min_length=2, max_length=2000)
    assessment_id: int | None = Field(default=None, gt=0)

class RagRequest(BaseModel):
    question: str = Field(min_length=2, max_length=2000)
