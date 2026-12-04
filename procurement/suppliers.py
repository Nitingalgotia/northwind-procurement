"""Who Northwind can buy from."""

# agreement = an existing supply agreement; kyc = onboarding checks passed
SUPPLIERS = {
    "Apex Fasteners":      {"agreement": True,  "kyc": True},
    "Sundaram Castings":   {"agreement": True,  "kyc": True},
    "Meridian Logistics":  {"agreement": True,  "kyc": True},
    "Borealis Industrial": {"agreement": True,  "kyc": True},
    "Kaveri Tools":        {"agreement": False, "kyc": True},
    "Zenith Packaging":    {"agreement": False, "kyc": False},
}


def is_known(name: str) -> bool:
    """True if the supplier is in the registry."""
    return name in SUPPLIERS


def has_agreement(name: str) -> bool:
    """True if we have an existing supply agreement with the supplier."""
    return SUPPLIERS[name]["agreement"]


def kyc_passed(name: str) -> bool:
    """True if the supplier has passed onboarding (KYC) checks."""
    return SUPPLIERS[name]["kyc"]
