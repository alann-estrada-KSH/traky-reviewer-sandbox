import unittest

from restaurant.navigation import (
    Destination,
    should_load_subcategories,
    visible_marker,
)
from restaurant.session_controller import SessionController


class RegressionTests(unittest.TestCase):
    def test_busy_flag_is_restored_when_persistence_fails(self):
        controller = SessionController()

        def fail():
            raise RuntimeError("database unavailable")

        self.assertFalse(controller.finalize_order(fail))
        self.assertFalse(controller.busy)

    def test_menu_does_not_keep_a_stale_marker(self):
        self.assertIsNone(visible_marker(Destination.MENU, "table-12"))

    def test_subcategories_only_load_for_categories(self):
        self.assertTrue(should_load_subcategories(Destination.CATEGORY))
        self.assertFalse(should_load_subcategories(Destination.ORDER))
        self.assertFalse(should_load_subcategories(Destination.MENU))


if __name__ == "__main__":
    unittest.main()
