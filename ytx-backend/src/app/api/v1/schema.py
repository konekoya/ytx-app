from pydantic import BaseModel, HttpUrl


class YouTubeSubmit(BaseModel):
    url: HttpUrl
