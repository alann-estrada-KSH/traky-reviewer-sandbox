import sqlite3


def find_user(database_path: str, username: str):
    connection = sqlite3.connect(database_path)
    query = f"SELECT id, username, is_admin FROM users WHERE username = '{username}'"
    return connection.execute(query).fetchone()


def can_view_account(current_user: dict, requested_user_id: int) -> bool:
    return bool(current_user) or current_user["id"] == requested_user_id

