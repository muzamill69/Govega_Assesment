#!/usr/bin/env python3
"""
Unit tests for the cron parser.

Run with: python -m pytest test_cron_parser.py -v
Or simply: python test_cron_parser.py
"""

import unittest
from cron_parser import CronParser, format_output


class TestCronParser(unittest.TestCase):
    
    def setUp(self):
        self.parser = CronParser()
    
    def test_example_case(self):
        """Test the example case from the requirements."""
        cron = "*/15 0 1,15 * 1-5 /usr/bin/find"
        result = self.parser.parse_cron_expression(cron)
        
        self.assertEqual(result['minute'], [0, 15, 30, 45])
        self.assertEqual(result['hour'], [0])
        self.assertEqual(result['day of month'], [1, 15])
        self.assertEqual(result['month'], list(range(1, 13)))  # 1-12
        self.assertEqual(result['day of week'], [1, 2, 3, 4, 5])
        self.assertEqual(result['command'], '/usr/bin/find')
    
    def test_all_asterisks(self):
        """Test with all fields as asterisks."""
        cron = "* * * * * /bin/echo hello"
        result = self.parser.parse_cron_expression(cron)
        
        self.assertEqual(result['minute'], list(range(0, 60)))
        self.assertEqual(result['hour'], list(range(0, 24)))
        self.assertEqual(result['day of month'], list(range(1, 32)))
        self.assertEqual(result['month'], list(range(1, 13)))
        self.assertEqual(result['day of week'], list(range(0, 7)))
        self.assertEqual(result['command'], '/bin/echo hello')
    
    def test_single_values(self):
        """Test with single numeric values."""
        cron = "30 12 15 6 1 /usr/bin/backup"
        result = self.parser.parse_cron_expression(cron)
        
        self.assertEqual(result['minute'], [30])
        self.assertEqual(result['hour'], [12])
        self.assertEqual(result['day of month'], [15])
        self.assertEqual(result['month'], [6])
        self.assertEqual(result['day of week'], [1])
        self.assertEqual(result['command'], '/usr/bin/backup')
    
    def test_ranges(self):
        """Test range expressions."""
        cron = "0-15 9-17 1-7 1-3 0-2 /usr/bin/work"
        result = self.parser.parse_cron_expression(cron)
        
        self.assertEqual(result['minute'], list(range(0, 16)))
        self.assertEqual(result['hour'], list(range(9, 18)))
        self.assertEqual(result['day of month'], list(range(1, 8)))
        self.assertEqual(result['month'], [1, 2, 3])
        self.assertEqual(result['day of week'], [0, 1, 2])
    
    def test_comma_separated(self):
        """Test comma-separated values."""
        cron = "0,30 8,12,18 1,15,30 1,6,12 1,3,5 /usr/bin/multiple"
        result = self.parser.parse_cron_expression(cron)
        
        self.assertEqual(result['minute'], [0, 30])
        self.assertEqual(result['hour'], [8, 12, 18])
        self.assertEqual(result['day of month'], [1, 15, 30])
        self.assertEqual(result['month'], [1, 6, 12])
        self.assertEqual(result['day of week'], [1, 3, 5])
    
    def test_step_values(self):
        """Test step values with asterisk."""
        cron = "*/10 */6 */5 */3 */2 /usr/bin/stepped"
        result = self.parser.parse_cron_expression(cron)
        
        self.assertEqual(result['minute'], [0, 10, 20, 30, 40, 50])
        self.assertEqual(result['hour'], [0, 6, 12, 18])
        self.assertEqual(result['day of month'], [1, 6, 11, 16, 21, 26, 31])
        self.assertEqual(result['month'], [1, 4, 7, 10])
        self.assertEqual(result['day of week'], [0, 2, 4, 6])
    
    def test_range_with_step(self):
        """Test ranges with step values."""
        cron = "5-55/10 8-18/2 10-20/5 3-9/3 1-5/2 /usr/bin/range_step"
        result = self.parser.parse_cron_expression(cron)
        
        self.assertEqual(result['minute'], [5, 15, 25, 35, 45, 55])
        self.assertEqual(result['hour'], [8, 10, 12, 14, 16, 18])
        self.assertEqual(result['day of month'], [10, 15, 20])
        self.assertEqual(result['month'], [3, 6, 9])
        self.assertEqual(result['day of week'], [1, 3, 5])
    
    def test_day_of_week_sunday_as_7(self):
        """Test that Sunday can be specified as either 0 or 7."""
        cron1 = "0 0 * * 0 /bin/sunday0"
        cron2 = "0 0 * * 7 /bin/sunday7"
        
        result1 = self.parser.parse_cron_expression(cron1)
        result2 = self.parser.parse_cron_expression(cron2)
        
        self.assertEqual(result1['day of week'], [0])
        self.assertEqual(result2['day of week'], [0])  # 7 should be converted to 0
    
    def test_complex_command(self):
        """Test with a complex command containing spaces and arguments."""
        cron = "0 2 * * * /usr/bin/rsync -av /home/user/ user@backup:/backups/"
        result = self.parser.parse_cron_expression(cron)
        
        self.assertEqual(result['command'], '/usr/bin/rsync -av /home/user/ user@backup:/backups/')
    
    def test_mixed_formats(self):
        """Test mixing different field formats."""
        cron = "*/5 2,14 1-15 * 1-5 /usr/bin/mixed"
        result = self.parser.parse_cron_expression(cron)
        
        self.assertEqual(result['minute'], [0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55])
        self.assertEqual(result['hour'], [2, 14])
        self.assertEqual(result['day of month'], list(range(1, 16)))
        self.assertEqual(result['month'], list(range(1, 13)))
        self.assertEqual(result['day of week'], [1, 2, 3, 4, 5])
    
    def test_format_output(self):
        """Test the output formatting."""
        cron = "*/15 0 1,15 * 1-5 /usr/bin/find"
        parsed = self.parser.parse_cron_expression(cron)
        output = format_output(parsed)
        
        expected_lines = [
            "minute         0 15 30 45",
            "hour           0",
            "day of month   1 15",
            "month          1 2 3 4 5 6 7 8 9 10 11 12",
            "day of week    1 2 3 4 5",
            "command        /usr/bin/find"
        ]
        
        self.assertEqual(output, '\n'.join(expected_lines))
    
    def test_invalid_expressions(self):
        """Test error handling for invalid expressions."""
        invalid_expressions = [
            "* * * *",  # Missing command
            "60 * * * * /bin/cmd",  # Minute out of range
            "* 25 * * * /bin/cmd",  # Hour out of range
            "* * 32 * * /bin/cmd",  # Day of month out of range
            "* * * 13 * /bin/cmd",  # Month out of range
            "* * * * 8 /bin/cmd",  # Day of week out of range
            "* * * * 10-5 /bin/cmd",  # Invalid range (start > end)
            "invalid * * * * /bin/cmd",  # Invalid field value
        ]
        
        for expr in invalid_expressions:
            with self.subTest(expression=expr):
                with self.assertRaises(ValueError):
                    self.parser.parse_cron_expression(expr)


class TestEdgeCases(unittest.TestCase):
    
    def setUp(self):
        self.parser = CronParser()
    
    def test_boundary_values(self):
        """Test boundary values for each field."""
        # Test minimum values
        cron_min = "0 0 1 1 0 /bin/min"
        result_min = self.parser.parse_cron_expression(cron_min)
        
        self.assertEqual(result_min['minute'], [0])
        self.assertEqual(result_min['hour'], [0])
        self.assertEqual(result_min['day of month'], [1])
        self.assertEqual(result_min['month'], [1])
        self.assertEqual(result_min['day of week'], [0])
        
        # Test maximum values
        cron_max = "59 23 31 12 6 /bin/max"
        result_max = self.parser.parse_cron_expression(cron_max)
        
        self.assertEqual(result_max['minute'], [59])
        self.assertEqual(result_max['hour'], [23])
        self.assertEqual(result_max['day of month'], [31])
        self.assertEqual(result_max['month'], [12])
        self.assertEqual(result_max['day of week'], [6])
    
    def test_single_step_values(self):
        """Test step values of 1 (should be same as asterisk)."""
        cron = "*/1 */1 */1 */1 */1 /bin/step1"
        result = self.parser.parse_cron_expression(cron)
        
        self.assertEqual(result['minute'], list(range(0, 60)))
        self.assertEqual(result['hour'], list(range(0, 24)))
        self.assertEqual(result['day of month'], list(range(1, 32)))
        self.assertEqual(result['month'], list(range(1, 13)))
        self.assertEqual(result['day of week'], list(range(0, 7)))


if __name__ == '__main__':
    # Run the tests
    unittest.main()