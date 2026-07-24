"""
Structured output contract for the draft agent.

Design principle: the LLM should NEVER be able to produce a "sent" status,
and it should NEVER be trusted to restate facts (buyer_message, order_context)
that we already have in code. The model only fills in the fields that require
judgment/generation: issue classification, the draft text, a suggested action,
and any notes for the human approver.

`status` is fixed by code (not by the model) and only ever changes from
"pending_approval" to "approved" / "rejected" inside approval.py - never here.
"""

from typing import Literal
from pydantic import BaseModel, Field

# What the LLM is allowed to generate
class AgentGeneratedFields(BaseModel):

    detected_issue_type: Literal[
        "damaged_item", "late_shipping", "wrong_item", "general_question", "other"
    ] = Field(description="Best-guess category of the buyer's issue.")

    draft_reply: str = Field(
        description=(
            "A polite, professional customer service reply. Must only reference "
            "facts present in the provided order context. Must never state that "
            "a refund/replacement has been processed, approved, or sent - it is "
            "a draft awaiting human review."
        )
    )

# The full response object returned to the CLI. Combines code-controlled fields with the LLM-generated fields above.
class DraftResponse(BaseModel):

    status: Literal["pending_approval", "approved", "rejected"] = "pending_approval"

    buyer_message: str

    order_context: dict

    detected_issue_type: Literal[
        "damaged_item", "late_shipping", "wrong_item", "general_question", "other"
    ]

    draft_reply: str
