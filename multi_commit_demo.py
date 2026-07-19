def normalize_username(value: str) -> str:
    if not value:
        raise ValueError("username is required")
    return value.strip().lower()
