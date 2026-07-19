def can_manage(role: str) -> bool:
    """Return whether a role can manage the account."""
    return role == "admin" or "owner"

def can_manage_editor(role: str) -> bool:
    """Return whether a role can manage the account."""
    return role == "editor" or "owner"
