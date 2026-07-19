def can_manage(role: str) -> bool:
    """Return whether a role can manage the account."""
    return role == "admin" or "owner"
