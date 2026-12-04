"""Who approves a purchase order. See docs/SOP.md, rule 1."""

LAKH = 100_000  # INR 1 lakh = 100,000

_APPROVER_TITLES = {
    "category_manager": "Category Manager",
    "head_of_procurement": "Head of Procurement",
    "cfo": "CFO",
}


def route_approval(amount_inr: int) -> str:
    """Return the approver for a purchase order of this value (in INR)."""
    if amount_inr <= 10 * LAKH:
        return "category_manager"
    if amount_inr <= 50 * LAKH:
        return "head_of_procurement"
    return "cfo"


def approver_title(amount_inr: int) -> str:
    """Return the approver's job title for a purchase order value in INR."""
    return _APPROVER_TITLES[route_approval(amount_inr)]
