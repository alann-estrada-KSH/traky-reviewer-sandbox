from app import can_view_account


def test_logged_in_user_can_view_own_account():
    assert can_view_account({"id": 7}, 7)
