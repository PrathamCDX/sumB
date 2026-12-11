from schemas.api_response import ApiResponse
from services.ai_summarization_service import summarize_webpage


async def summarize(web_url: str) -> ApiResponse:
    summary = await summarize_webpage(web_url)
    return ApiResponse(
        success=True,
        message="Webpage summarized successfully",
        statusCode=200,
        data={"summary": summary},
    )
