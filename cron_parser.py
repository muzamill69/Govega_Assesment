#!/usr/bin/env python3
"""
Cron Expression Parser

A command line application that parses a cron string and expands each field
to show the times at which it will run.

Usage: python cron_parser.py "*/15 0 1,15 * 1-5 /usr/bin/find"
"""

import sys
import re
from typing import List, Set


class CronParser:
    """Parser for standard cron expressions with five time fields plus command."""
    
    # Field ranges and names
    FIELD_RANGES = {
        'minute': (0, 59),
        'hour': (0, 23),
        'day of month': (1, 31),
        'month': (1, 12),
        'day of week': (0, 6)  # 0 = Sunday, 6 = Saturday (but we'll accept 1-7 as well)
    }
    
    FIELD_NAMES = ['minute', 'hour', 'day of month', 'month', 'day of week']
    
    def __init__(self):
        pass
    
    def parse_cron_expression(self, cron_string: str) -> dict:
        """
        Parse a cron expression and return expanded field values.
        
        Args:
            cron_string: Full cron expression including command
            
        Returns:
            Dictionary with field names as keys and lists of values
        """
        parts = cron_string.strip().split()
        
        if len(parts) < 6:
            raise ValueError("Cron expression must have 5 time fields plus a command")
        
        # Extract time fields and command
        time_fields = parts[:5]
        command = ' '.join(parts[5:])
        
        result = {}
        
        # Parse each time field
        for i, (field_name, field_value) in enumerate(zip(self.FIELD_NAMES, time_fields)):
            min_val, max_val = self.FIELD_RANGES[field_name]
            expanded_values = self._expand_field(field_value, min_val, max_val, field_name)
            result[field_name] = sorted(expanded_values)
        
        result['command'] = command
        return result
    
    def _expand_field(self, field_value: str, min_val: int, max_val: int, field_name: str) -> Set[int]:
        """
        Expand a single cron field to all possible values.
        
        Args:
            field_value: The cron field string (e.g., "*/15", "1,15", "1-5")
            min_val: Minimum allowed value for this field
            max_val: Maximum allowed value for this field
            field_name: Name of the field (for special handling)
            
        Returns:
            Set of integer values
        """
        if field_value == '*':
            return set(range(min_val, max_val + 1))
        
        values = set()
        
        # Handle comma-separated values
        for part in field_value.split(','):
            part = part.strip()
            values.update(self._parse_field_part(part, min_val, max_val, field_name))
        
        return values
    
    def _parse_field_part(self, part: str, min_val: int, max_val: int, field_name: str) -> Set[int]:
        """Parse a single part of a field (handling ranges, steps, etc.)"""
        values = set()
        
        # Handle step values (e.g., */15, 1-5/2)
        if '/' in part:
            range_part, step_part = part.split('/', 1)
            step = int(step_part)
            
            if range_part == '*':
                # */step format
                for val in range(min_val, max_val + 1, step):
                    values.add(val)
            else:
                # range/step format
                range_values = self._parse_range(range_part, min_val, max_val, field_name)
                for val in range_values:
                    if (val - min_val) % step == 0:
                        values.add(val)
        
        # Handle ranges (e.g., 1-5)
        elif '-' in part:
            values.update(self._parse_range(part, min_val, max_val, field_name))
        
        # Handle single values
        else:
            val = self._parse_single_value(part, field_name)
            if min_val <= val <= max_val:
                values.add(val)
            else:
                raise ValueError(f"Value {val} out of range for {field_name} ({min_val}-{max_val})")
        
        return values
    
    def _parse_range(self, range_str: str, min_val: int, max_val: int, field_name: str) -> Set[int]:
        """Parse a range string like '1-5'"""
        try:
            start_str, end_str = range_str.split('-', 1)
            start = self._parse_single_value(start_str, field_name)
            end = self._parse_single_value(end_str, field_name)
            
            if start > end:
                raise ValueError(f"Invalid range {range_str}: start > end")
            
            return set(range(start, end + 1))
        except ValueError as e:
            raise ValueError(f"Invalid range format '{range_str}': {e}")
    
    def _parse_single_value(self, value_str: str, field_name: str) -> int:
        """Parse a single value, handling day of week special cases"""
        try:
            val = int(value_str)
            
            # Handle day of week: accept both 0-6 and 1-7 formats
            if field_name == 'day of week':
                if val == 7:  # Sunday as 7
                    val = 0
                elif val < 0 or val > 7:
                    raise ValueError(f"Day of week must be 0-6 or 1-7, got {val}")
            
            return val
        except ValueError:
            raise ValueError(f"Invalid numeric value: {value_str}")


def format_output(parsed_cron: dict) -> str:
    """Format the parsed cron data as a table."""
    lines = []
    
    # Format time fields
    for field_name in CronParser.FIELD_NAMES:
        values = parsed_cron[field_name]
        values_str = ' '.join(map(str, values))
        # Field name takes first 14 columns
        lines.append(f"{field_name:<14} {values_str}")
    
    # Add command
    lines.append(f"{'command':<14} {parsed_cron['command']}")
    
    return '\n'.join(lines)


def main():
    """Main entry point for the command line application."""
    if len(sys.argv) != 2:
        print("Usage: python cron_parser.py \"<cron-expression>\"", file=sys.stderr)
        print("Example: python cron_parser.py \"*/15 0 1,15 * 1-5 /usr/bin/find\"", file=sys.stderr)
        sys.exit(1)
    
    cron_expression = sys.argv[1]
    
    try:
        parser = CronParser()
        parsed = parser.parse_cron_expression(cron_expression)
        output = format_output(parsed)
        print(output)
    except Exception as e:
        print(f"Error parsing cron expression: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()