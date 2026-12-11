from services.auth_service import authenticate_or_create_user
from schemas.api_response import ApiResponse


def authenticate(authorization: str | None) -> ApiResponse:
    token = authenticate_or_create_user(authorization)
    return ApiResponse(
        success=True,
        message="Authentication successful",
        statusCode=200,
        data={"token": token},
    )
