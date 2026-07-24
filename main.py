"""
Convenience entry point: runs all 4 test cases through the full
draft -> approval gate pipeline, one at a time.
"""
import sys
from src.approval import run_single_case

def get_user_input() -> tuple[str, dict]:
    print("--- Customer Service Draft Agent ---\n")
    buyer_message = input("Enter the customer's message:\n ").strip()

    print("\nNow enter order details (press Enter to skip a field if unknown):")
    item = input("  Item: ").strip()
    order_date = input("  Order date (e.g. 2026-07-10): ").strip()
    price = input("  Price (e.g. $45.00): ").strip()
    extra = input("  Anything else relevant (e.g. expected delivery date)? ").strip()

    order_context = {}
    if item:
        order_context["item"] = item
    if order_date:
        order_context["order_date"] = order_date
    if price:
        order_context["price"] = price
    if extra:
        order_context["notes"] = extra

    return buyer_message, order_context


if __name__ == "__main__":
    buyer_message, order_context = get_user_input()

    if not buyer_message:
        print("No message entered, exiting.")
        sys.exit(0)

    result = run_single_case(buyer_message, order_context)
    print(f"\nFinal status: {result.status}")