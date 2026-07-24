"""
Draft agent: takes a buyer message + order context, calls the local LLM,
and returns a structured DraftResponse.

Important: this file has NO code path that marks anything "sent." It only
ever returns status="pending_approval" (the schema's default). Approval and
"sending" happen exclusively in approval.py.
"""

import os
from dotenv import load_dotenv
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

from src.schema import AgentGeneratedFields, DraftResponse
from src.prompts import SYSTEM_PROMPT

load_dotenv()

OLLAMA_MODEL = os.getenv("OLLAMA_MODEL")
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL")


def _build_llm():
    llm = ChatOllama(
        model=OLLAMA_MODEL,
        base_url=OLLAMA_BASE_URL,
        temperature=0.3,  # low-ish, we want consistency over creativity here
    )
    # Structured output: LangChain handles prompting the model to emit
    # something matching AgentGeneratedFields and parses/validates it.
    return llm.with_structured_output(AgentGeneratedFields)


_prompt = ChatPromptTemplate.from_messages(
    [
        ("system", SYSTEM_PROMPT),
        (
            "human",
            "Buyer message:\n\n{buyer_message}\n\n"
            "Order context:\n\n{order_context}\n\n"
            "Draft an appropriate reply following the rules above.",
        ),
    ]
)


def draft_reply(buyer_message: str, order_context: dict) -> DraftResponse:
    """
    Generate a draft customer service reply.

    Returns a DraftResponse with status="pending_approval" — always.
    Never raises on model formatting issues silently; if the model output
    can't be parsed into AgentGeneratedFields after a retry, we surface
    that clearly rather than pretending it succeeded.
    """
    llm = _build_llm()
    chain = _prompt | llm

    generated: AgentGeneratedFields | None = None
    last_error: Exception | None = None

    for attempt in range(2): 
        try:
            generated = chain.invoke(
                {"buyer_message": buyer_message, "order_context": order_context}
            )
            break
        except Exception as e:
            last_error = e
            continue

    if generated is None:
        
        raise RuntimeError(
            f"Draft agent failed to produce valid structured output "
            f"after retries. Last error: {last_error}"
        )

    return DraftResponse(
        status="pending_approval", 
        buyer_message=buyer_message, 
        order_context=order_context, 
        detected_issue_type=generated.detected_issue_type,
        draft_reply=generated.draft_reply,
    )