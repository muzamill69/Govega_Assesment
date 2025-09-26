Cron Expression Parser
A command-line application that parses standard cron expressions and expands each field to show the times at which it will run.

# Features
Parses standard 5-field cron expressions (minute, hour, day of month, month, day of week) plus command
Supports all standard cron field formats:
Asterisk (*) - all values
Numbers (15) - specific values
Ranges (1-5) - range of values
Lists (1,15,30) - comma-separated values
Steps (*/15, 1-5/2) - step values
Handles day of week in both formats (0-6 and 1-7, where 7=Sunday=0)
Comprehensive error handling and validation
Clean table-formatted output


# Requirements
Python 3.6 or higher
No external dependencies (uses only Python standard library)
Installation
Clone or download the files:
cron_parser.py - Main application
test_cron_parser.py - Unit tests
README.md - This documentation

Make the script executable (optional):
bash
   chmod +x cron_parser.py
Usage
Basic Usage
bash
python cron_parser.py "<cron-expression>"
Examples
bash
# Example from requirements
python cron_parser.py "*/15 0 1,15 * 1-5 /usr/bin/find"
Output:

minute         0 15 30 45
hour           0
day of month   1 15
month          1 2 3 4 5 6 7 8 9 10 11 12
day of week    1 2 3 4 5
command        /usr/bin/find
bash
# Run every hour on weekdays
python cron_parser.py "0 * * * 1-5 /usr/bin/hourly_task"
bash
# Run every 10 minutes during business hours
python cron_parser.py "*/10 9-17 * * * /usr/bin/business_task"
bash
# Complex command with arguments
python cron_parser.py "30 2 * * 0 /usr/bin/rsync -av /home/user/ backup@server:/backups/"
Supported Cron Field Formats
Format	Description	Example	Expands to
*	All values	* (in minute field)	0 1 2 ... 59
N	Specific value	15	15
N-M	Range of values	1-5	1 2 3 4 5
N,M,O	List of values	1,15,30	1 15 30
*/N	Every N values	*/15 (in minute field)	0 15 30 45
N-M/O	Every O values in range N-M	10-50/10	10 20 30 40 50
Field Ranges
Field	Range	Description
Minute	0-59	Minutes in an hour
Hour	0-23	Hours in a day (24-hour format)
Day of Month	1-31	Day of the month
Month	1-12	Month of the year
Day of Week	0-6 (or 1-7)	Day of the week (0=Sunday, 6=Saturday; 7=Sunday)
Testing
Running Tests
bash
# Using pytest (recommended)
python -m pytest test_cron_parser.py -v

# Or using unittest
python test_cron_parser.py

# Or running specific test methods
python -c "import test_cron_parser; import unittest; unittest.main(module=test_cron_parser, argv=[''], exit=False)"
Test Coverage
The test suite includes:

Example case from requirements
All cron field formats (asterisk, ranges, lists, steps)
Boundary value testing
Day of week special handling (0 and 7 for Sunday)
Complex commands with spaces and arguments
Error handling for invalid expressions
Output formatting verification
Error Handling
The application provides clear error messages for invalid inputs:

Invalid number of fields
Values out of range for each field
Invalid range formats (start > end)
Invalid numeric values
Malformed expressions
Example:

bash
python cron_parser.py "60 * * * * /bin/cmd"
# Error: Value 60 out of range for minute (0-59)
Architecture
Key Components
CronParser class: Main parsing logic
parse_cron_expression(): Entry point for parsing
_expand_field(): Expands individual cron fields
_parse_field_part(): Handles specific field formats
_parse_range(): Processes range expressions
_parse_single_value(): Handles individual values
format_output(): Formats parsed data as a table
main(): Command-line interface
Design Decisions
Separation of Concerns: Parsing logic is separate from formatting and CLI handling
Comprehensive Validation: Each field value is validated against its allowed range
Flexible Day of Week: Supports both 0-6 and 1-7 formats (common cron variations)
Robust Error Handling: Clear error messages help users identify and fix issues
Extensible Design: Easy to add new field types or formats
Limitations
Only supports standard 5-field cron format (does not support seconds field or special strings like @yearly)
Does not validate day-of-month against specific months (e.g., February 31st is not flagged as invalid)
Does not handle timezone specifications
Extension Ideas
For future enhancements, consider:

Support for special time strings (@yearly, @monthly, etc.)
Seconds field support (6-field cron)
Timezone handling
Calendar validation (valid days per month)
Next execution time calculation
Cron expression generation from natural language
Configuration file support for multiple cron jobs
Development
Adding New Features
Extend the CronParser class with new methods
Add corresponding unit tests in test_cron_parser.py
Update documentation and examples
Ensure backward compatibility
Code Style
Follow PEP 8 Python style guidelines
Use type hints where appropriate
Include comprehensive docstrings
Maintain test coverage above 90%


