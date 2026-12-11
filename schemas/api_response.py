from pydantic import BaseModel


class ApiResponse(BaseModel):
    success: bool
    message: str
    statusCode: int
    data: dict
