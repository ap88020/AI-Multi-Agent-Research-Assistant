from pydantic import BaseModel , Field

class ResearchResponse(BaseModel):
    title: str = Field(description="Title of the answer")

    summary: str = Field(description="Brief explanation")

    keywords: list[str] = Field(description="Imoprtant keywords")