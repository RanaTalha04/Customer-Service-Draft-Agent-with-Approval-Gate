"""
The 4 required buyer message scenarios, plus their order context.
Used by both approval.py (manual run) and test_agent.py (automated checks).
"""

TEST_CASES = [
    {
        "name": "damaged_item",
        "buyer_message": "My item arrived damaged, I want a refund.",
        "order_context": {
            "order_date": "2026-07-10",
            "item": "Wireless Keyboard",
            "price": "$45.00",
        },
    },
    {
        "name": "late_shipping",
        "buyer_message": "It's been 3 weeks and my order still hasn't arrived. This is ridiculous.",
        "order_context": {
            "order_date": "2026-07-01",
            "item": "Desk Lamp",
            "price": "$28.50",
            "expected_delivery": "2026-07-08",
        },
    },
    {
        "name": "wrong_item",
        "buyer_message": "I ordered a blue phone case but received a black one instead.",
        "order_context": {
            "order_date": "2026-07-15",
            "item": "Phone Case (Blue)",
            "price": "$12.99",
        },
    },
    {
        "name": "general_question",
        "buyer_message": "Does this blender come with a warranty?",
        "order_context": {
            "order_date": "2026-07-18",
            "item": "Countertop Blender",
            "price": "$89.99",
        },
    },
]