from fastapi import APIRouter, Header

from controllers.auth_controller import authenticate
from schemas.api_response import ApiResponse

router = APIRouter(prefix="/api/auth", tags=["auth"])


@router.post("", response_model=ApiResponse)
def create_or_authenticate_user(
    authorization: str | None = Header(default=None),
) -> ApiResponse:
    return authenticate(authorization)
