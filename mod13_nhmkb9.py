import unittest
from stock_visualizer import (
    validate_symbol,
    validate_chart_type,
    validate_time_series,
    validate_date_format,
    validate_date_range
)

class TestProject3Inputs(unittest.TestCase):

    # TEST: Stock Symbol
    def test_valid_symbol(self):
        self.assertTrue(validate_symbol("AAPL"))

    def test_symbol_too_long(self):
        self.assertFalse(validate_symbol("ABCDEFGH"))

    def test_symbol_lowercase(self):
        self.assertFalse(validate_symbol("msft"))

    def test_symbol_mixed_case(self):
        self.assertFalse(validate_symbol("GoOg"))

    def test_symbol_with_number(self):
        self.assertFalse(validate_symbol("AAPL1"))

    # TEST: Chart Type
    def test_chart_type_line(self):
        self.assertTrue(validate_chart_type("1"))

    def test_chart_type_bar(self):
        self.assertTrue(validate_chart_type("2"))

    def test_chart_type_invalid(self):
        self.assertFalse(validate_chart_type("3"))

    # TEST: Time Series Option
    def test_valid_time_series(self):
        for ts in ["1", "2", "3", "4"]:
            self.assertTrue(validate_time_series(ts))

    def test_invalid_time_series(self):
        self.assertFalse(validate_time_series("5"))
        self.assertFalse(validate_time_series("0"))
        self.assertFalse(validate_time_series("10"))

    # TEST: Date Format
    def test_valid_date(self):
        self.assertTrue(validate_date_format("2023-10-15"))

    def test_invalid_date_format(self):
        self.assertFalse(validate_date_format("10-15-2023"))
        self.assertFalse(validate_date_format("2023/10/15"))
        self.assertFalse(validate_date_format("2023.10.15"))

    def test_invalid_date_nonexistent(self):
        self.assertFalse(validate_date_format("2023-02-30"))

    # TEST: Date Range
    def test_valid_date_range(self):
        self.assertTrue(validate_date_range("2020-01-01", "2020-12-31"))

    def test_invalid_date_range(self):
        self.assertFalse(validate_date_range("2021-12-31", "2021-01-01"))

    def test_date_range_equal_dates(self):
        self.assertTrue(validate_date_range("2023-05-05", "2023-05-05")) 

if __name__ == "__main__":
    unittest.main()