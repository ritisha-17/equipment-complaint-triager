
from pydantic import BaseModel
from typing import Optional, Literal


class ComplaintOutput(BaseModel):
    equipment: str
    urgency: Literal["low", "medium", "high"]
    hospital: Optional[str] = None
    next_action: str
