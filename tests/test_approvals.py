from procurement.approvals import LAKH, approver_title, route_approval


def test_small_order_goes_to_category_manager():
    assert route_approval(2 * LAKH) == "category_manager"


def test_exactly_10_lakh_goes_to_category_manager():
    # SOP rule 1: "up to INR 10 lakh" includes 10 lakh itself
    assert route_approval(10 * LAKH) == "category_manager"


def test_mid_order_goes_to_head_of_procurement():
    assert route_approval(32 * LAKH) == "head_of_procurement"


def test_large_order_goes_to_cfo():
    assert route_approval(75 * LAKH) == "cfo"


def test_approver_title_matches_routed_approver():
    assert approver_title(10 * LAKH) == "Category Manager"
    assert approver_title(32 * LAKH) == "Head of Procurement"
    assert approver_title(75 * LAKH) == "CFO"
