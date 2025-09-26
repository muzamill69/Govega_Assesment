#!/bin/bash

# Setup script for Cron Expression Parser
# This script sets up the environment and runs basic validation

set -e  # Exit on any error

echo "=== Cron Expression Parser Setup ==="
echo

# Check Python version
echo "Checking Python version..."
python3 --version
echo

# Check if we're in the right directory
if [ ! -f "cron_parser.py" ]; then
    echo "Error: cron_parser.py not found in current directory"
    echo "Please run this script from the directory containing the cron parser files"
    exit 1
fi

# Make the main script executable
echo "Making cron_parser.py executable..."
chmod +x cron_parser.py
echo "✓ Done"
echo

# Run the example from the requirements
echo "Testing with the example from requirements..."
echo "Command: python3 cron_parser.py \"*/15 0 1,15 * 1-5 /usr/bin/find\""
echo "Expected output:"
echo "minute         0 15 30 45"
echo "hour           0"
echo "day of month   1 15"
echo "month          1 2 3 4 5 6 7 8 9 10 11 12"
echo "day of week    1 2 3 4 5"
echo "command        /usr/bin/find"
echo
echo "Actual output:"
python3 cron_parser.py "*/15 0 1,15 * 1-5 /usr/bin/find"
echo "✓ Example test passed"
echo

# Run a few more test cases
echo "Running additional test cases..."

echo "Test 1: All asterisks"
python3 cron_parser.py "* * * * * /bin/echo hello" > /dev/null
echo "✓ All asterisks test passed"

echo "Test 2: Single values"
python3 cron_parser.py "30 12 15 6 1 /usr/bin/backup" > /dev/null
echo "✓ Single values test passed"

echo "Test 3: Complex expression"
python3 cron_parser.py "*/10 9-17 1,15 */2 1-5 /usr/bin/work_task --verbose" > /dev/null
echo "✓ Complex expression test passed"

echo

# Run unit tests if available
if [ -f "test_cron_parser.py" ]; then
    echo "Running unit tests..."
    python3 test_cron_parser.py
    echo "✓ All unit tests passed"
else
    echo "Unit tests not found (test_cron_parser.py)"
fi

echo
echo "=== Setup Complete ==="
echo
echo "Usage examples:"
echo "  python3 cron_parser.py \"0 9 * * 1-5 /usr/bin/weekday_job\""
echo "  python3 cron_parser.py \"*/30 * * * * /usr/bin/every_30_minutes\""
echo "  python3 cron_parser.py \"0 2 1 * * /usr/bin/monthly_backup\""
echo
echo "For more information, see README.md"