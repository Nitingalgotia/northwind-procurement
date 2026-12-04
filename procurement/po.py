"""Process one purchase request from start to finish."""

from dataclasses import dataclass, field
from itertools import count

from procurement import suppliers
from procurement.approvals import route_approval
from procurement.rules import hold_reasons

_numbers = count(4471)


@dataclass
class PurchaseRequest:
    supplier: str
    item: str
    amount_inr: int


@dataclass
class Result:
    status: str                      # "needs_approval", "on_hold" or "rejected"
    approver: str | None = None
    reasons: list[str] = field(default_factory=list)
    po_number: str | None = None


def process(request: PurchaseRequest) -> Result:
    """Apply the SOP to one request."""
    if not suppliers.is_known(request.supplier):
        return Result(status="rejected", reasons=[f"unknown supplier: {request.supplier}"])
    reasons = hold_reasons(request.supplier, request.amount_inr)
    if reasons:
        return Result(status="on_hold", reasons=reasons)
    approver = route_approval(request.amount_inr)
    return Result(status="needs_approval", approver=approver, po_number=f"PO-{next(_numbers)}")
