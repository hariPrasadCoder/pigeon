from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class CalendarEventBase(BaseModel):
    title: str
    description: Optional[str] = None
    start_time: datetime
    end_time: datetime
    location: Optional[str] = None


class CalendarEventCreate(CalendarEventBase):
    attendees: Optional[List[str]] = []  # list of user_ids


class CalendarEventUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None
    location: Optional[str] = None


class CalendarEventResponse(CalendarEventBase):
    id: str
    created_by: str
    organization_id: str
    attendees: List[str] = []
    created_at: datetime
    created_by_ai: bool = False
    ai_context: Optional[str] = None

    class Config:
        from_attributes = True


class AvailabilityRequest(BaseModel):
    user_ids: List[str]
    start_time: datetime
    end_time: datetime


class AvailabilityResponse(BaseModel):
    available_slots: List[dict]
    conflicts: List[dict]
