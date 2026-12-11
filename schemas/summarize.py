from pydantic import BaseModel, HttpUrl


class SummarizeRequest(BaseModel):
    webUrl: HttpUrl
