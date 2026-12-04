from procurement.approvals import LAKH
from procurement.rules import hold_reasons


def test_agreement_supplier_needs_no_quotes():
    assert hold_reasons("Apex Fasteners", 20 * LAKH) == []


def test_new_supplier_without_kyc_goes_on_hold():
    assert "supplier KYC not complete" in hold_reasons("Zenith Packaging", 1 * LAKH)
