import os
import unittest
from datetime import time
from unittest.mock import patch

with patch.dict(os.environ, TELEGRAM_TOKEN="123456:test", WEATHER_API_KEY="test",
                DATABASE_URL="postgresql://localhost/test"):
    from handlers import parse_time_and_city


class NotificationTests(unittest.TestCase):
    def test_city_with_spaces(self):
        self.assertEqual(parse_time_and_city("09:30, Нижний Новгород"),
                         {"time": time(9, 30), "city": "Нижний Новгород"})

    def test_invalid_input(self):
        for value in ("24:01, Минск", "10:60, Минск", "09:30,  ", "Москва"):
            with self.subTest(value=value):
                self.assertIsNone(parse_time_and_city(value))
