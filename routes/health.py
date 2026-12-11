from fastapi import APIRouter

from schemas.api_response import ApiResponse

router = APIRouter(tags=["health"])


@router.get("/health", response_model=ApiResponse)
def health_check() -> ApiResponse:
    return ApiResponse(
        success=True,
        message="Service is healthy",
        statusCode=200,
        data={"status": "healthy"},
    )
