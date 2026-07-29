import unittest

from service_app.cache import cache_ping


class CacheIntegrationTests(unittest.TestCase):
    def test_cache_service_responds(self):
        self.assertTrue(cache_ping())


if __name__ == "__main__":
    unittest.main()
