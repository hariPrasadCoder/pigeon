from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class OrganizationBase(BaseModel):
    name: str
    description: Optional[str] = None


class OrganizationCreate(OrganizationBase):
    pass


class OrganizationResponse(OrganizationBase):
    id: str
    created_at: datetime
    created_by: str

    class Config:
        from_attributes = True


class OrganizationMemberResponse(BaseModel):
    id: str
    user_id: str
    organization_id: str
    role: str  # 'admin' or 'member'
    status: str  # 'pending', 'approved', 'rejected'
    user_email: str
    user_name: str
    joined_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class JoinOrganizationRequest(BaseModel):
    organization_id: str


class ApproveMemberRequest(BaseModel):
    membership_id: str
    approved: bool
