from fastapi import APIRouter

from controllers.summarize_controller import summarize
from schemas.api_response import ApiResponse
from schemas.summarize import SummarizeRequest

router = APIRouter(prefix="/api/summarize", tags=["summarize"])


@router.post("", response_model=ApiResponse)
async def summarize_webpage(request: SummarizeRequest) -> ApiResponse:
    return await summarize(str(request.webUrl))
