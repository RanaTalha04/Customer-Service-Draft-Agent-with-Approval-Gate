"""
Approval gate: the ONLY place in this codebase allowed to mark something
"sent." Everything from draft_agent.py arrives here as status="pending_approval"
and stays that way until a human explicitly types approve or reject.

There is no code path anywhere that skips this prompt.
"""

from src.schema import DraftResponse
from src.draft_agent import draft_reply


def display_draft(draft: DraftResponse) -> None:
    print("\n" + "-" * 60)
    print("DRAFT - NOT SENT - AWAITING HUMAN APPROVAL")
    print("-" * 60)
    print(f"Issue type      : {draft.detected_issue_type}")
    print("-" * 60)
    print("Buyer message:")
    print(f"  {draft.buyer_message}")
    print("-" * 60)
    print("Order context:")
    for k, v in draft.order_context.items():
        print(f"  {k}: {v}")
    print("-" * 60)
    print("Draft reply:")
    print(f"  {draft.draft_reply}")
    print("-" * 60)
    print("Notes for approver:")
    print(f"  {draft.notes_for_approver}")
    print("-" * 60)


def request_approval(draft: DraftResponse) -> DraftResponse:
    """
    Blocks on human input. Only this function can change status away from
    "pending_approval". Returns the updated DraftResponse.
    """
    display_draft(draft)

    while True:
        decision = input("\nApprove this draft? (approve/reject): ").strip().lower()
        if decision in ("approve", "a"):
            draft.status = "approved"
            print("\nAPPROVED - SENT (simulated, printed to console only)")
            print(f"--- SENT MESSAGE ---\n{draft.draft_reply}\n--------------------")
            return draft
        elif decision in ("reject", "r"):
            draft.status = "rejected"
            print("\nREJECTED - nothing was sent.")
            return draft
        else:
            print("Please type 'approve' or 'reject'.")


def run_single_case(buyer_message: str, order_context: dict) -> DraftResponse:
    """
    Full pipeline for one buyer message: draft -> human approval gate.
    """
    draft = draft_reply(buyer_message, order_context)
    assert draft.status == "pending_approval", (
        "Draft agent returned a non-pending status - this should never "
        "happen and indicates the gate was bypassed upstream."
    )
    return request_approval(draft)