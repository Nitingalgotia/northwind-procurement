from procurement.approvals import LAKH
from procurement.po import PurchaseRequest, process


def test_unknown_supplier_is_rejected():
    assert process(PurchaseRequest("Acme Ltd", "bolts", LAKH)).status == "rejected"


def test_normal_request_needs_approval():
    result = process(PurchaseRequest("Sundaram Castings", "gearbox housings", 32 * LAKH))
    assert result.status == "needs_approval"
    assert result.approver == "head_of_procurement"
    assert result.po_number.startswith("PO-")
