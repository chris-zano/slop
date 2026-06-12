from datetime import datetime, timezone

from sqlalchemy.orm import Session

from ..models.user import User


def update_profile(db: Session, user: User, data) -> User:
    updates = data.model_dump(exclude_unset=True)
    for field, value in updates.items():
        setattr(user, field, value)
    user.updated_at = datetime.now(timezone.utc)
    db.commit()
    db.refresh(user)
    return user
