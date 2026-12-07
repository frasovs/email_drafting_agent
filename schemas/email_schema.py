from pydantic import BaseModel, Field


class EmailDraft(BaseModel):
    subject: str = Field(description="A concise email subject line")
    body: str = Field(description="The complete email body")
    tone: str = Field(description="The tone selected by the user")
