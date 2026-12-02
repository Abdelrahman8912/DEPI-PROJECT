import secrets

from fastapi import APIRouter, Depends, Header, HTTPException

from app import config 
from app.monitoring import get_analytics_summary

router = APIRouter()


def check_admin_password(x_admin_password: str = Header(default="")):
    """The admin dashboard sends its password in the X-Admin-Password header."""
    if not config.ADMIN_PASSWORD:
        raise HTTPException(status_code=503, detail="ADMIN_PASSWORD is not set on the server.")
    # compare_digest compares in constant time, so the password cannot be guessed by timing.
    if not secrets.compare_digest(x_admin_password.encode(), config.ADMIN_PASSWORD.encode()):
        raise HTTPException(status_code=401, detail="Wrong admin password.")


@router.get("/analytics", dependencies=[Depends(check_admin_password)])
def analytics():
    """The numbers shown on the admin dashboard (password protected)."""
    return get_analytics_summary()
