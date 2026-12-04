from procurement.approvals import LAKH
from procurement.rules import hold_reasons, needs_three_quotes


def test_purchase_above_5_lakh_without_agreement_needs_three_quotes():
    assert needs_three_quotes("Kaveri Tools", 5 * LAKH + 1)


def test_purchase_exactly_5_lakh_needs_no_quotes():
    assert not needs_three_quotes("Kaveri Tools", 5 * LAKH)


def test_below_5_lakh_needs_no_quotes():
    assert not needs_three_quotes("Kaveri Tools", 4 * LAKH)


def test_agreement_supplier_needs_no_quotes_above_threshold():
    assert not needs_three_quotes("Apex Fasteners", 20 * LAKH)


def test_agreement_supplier_needs_no_quotes():
    assert hold_reasons("Apex Fasteners", 20 * LAKH) == []


def test_new_supplier_without_kyc_goes_on_hold():
    assert "supplier KYC not complete" in hold_reasons("Zenith Packaging", 1 * LAKH)
