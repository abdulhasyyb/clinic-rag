# anything not listed here is denied
PERMISSIONS = {
    "doctor": {"read", "create", "delete"},
    "nurse": {"read", "create"},
}

def can(role: str, action: str) -> bool:
    return action in PERMISSIONS.get(role, set())
