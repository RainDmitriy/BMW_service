from fastapi import Depends, HTTPException
from security.auth import get_current_user
from models.user import User

def require_role(role_name: str):
    def _check(current_user: User = Depends(get_current_user)):
        if current_user.user_role != role_name:
            raise HTTPException(403, "Insufficient role")
        return current_user
    return _check
