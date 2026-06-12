from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr


class ProfileResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    email: EmailStr
    first_name: str | None
    last_name: str | None
    created_at: datetime | None
    updated_at: datetime | None


class ProfileUpdate(BaseModel):
    first_name: str | None = None
    last_name: str | None = None
