from pydantic import BaseModel

class ClaimerIsOwner(BaseModel):
    is_claimer_owner: bool
    reasoning: str