"""Checks a purchase order must pass before approval. See docs/SOP.md, rules 2 and 3."""

from procurement.approvals import LAKH
from procurement import suppliers


def needs_three_quotes(supplier: str, amount_inr: int) -> bool:
    """True if the purchase needs three written quotes."""
    return amount_inr > 5 * LAKH and not suppliers.has_agreement(supplier)


def hold_reasons(supplier: str, amount_inr: int) -> list[str]:
    """Reasons the purchase order must go on hold. An empty list means it can go ahead."""
    reasons = []
    if needs_three_quotes(supplier, amount_inr):
        reasons.append("needs three quotes")
    if not suppliers.kyc_passed(supplier):
        reasons.append("supplier KYC not complete")
    return reasons
