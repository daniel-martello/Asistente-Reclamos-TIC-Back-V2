from pydantic import BaseModel

class SummaryInputDto(BaseModel):
    text: str