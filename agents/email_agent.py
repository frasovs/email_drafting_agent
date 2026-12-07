from langchain_groq import ChatGroq

from config.settings import Settings
from prompts.email_prompts import EMAIL_DRAFT_PROMPT
from schemas.email_schema import EmailDraft


class EmailDraftingAgent:
    """First version: a prompt + chat model that returns a structured email draft."""

    def __init__(self, settings: Settings):
        self.model = ChatGroq(
            api_key=settings.groq_api_key,
            model=settings.groq_model,
            temperature=0.3,
        )

    def generate(self, request: str, tone: str, length: str) -> EmailDraft:
        prompt_value = EMAIL_DRAFT_PROMPT.invoke(
            {"request": request, "tone": tone, "length": length}
        )
        response = self.model.invoke(prompt_value)
        content = response.content

        if not isinstance(content, str):
            content = str(content)

        # A simple first-version parser. Later, we will replace this with
        # model-enforced structured output and stronger validation.
        subject = "Email Subject"  # Default subject if not found
        body = content.strip()

        lines = body.splitlines()
        if lines and lines[0].lower().startswith("subject:"):
            subject = lines[0].split(":", 1)[1].strip() or subject
            body = "\n".join(lines[1:]).strip()

        return EmailDraft(subject=subject, body=body, tone=tone)
