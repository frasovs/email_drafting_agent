from schemas.email_schema import EmailDraft


def test_email_draft_schema_accepts_valid_data():
    draft = EmailDraft(
        subject="Request for work from home",
        body="Hi [Manager],\nI would like to request...",
        tone="Professional",
    )

    assert draft.subject == "Request for work from home"
    assert draft.tone == "Professional"
    assert "request" in draft.body.lower()
