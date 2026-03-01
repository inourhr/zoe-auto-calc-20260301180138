"""Programmer Calculator - supports hex, binary, octal, and decimal operations."""


class Calculator:
    """A programmer calculator supporting multiple number bases and bitwise operations."""
    
    @staticmethod
    def parse(value):
        """
        Parse a number from various formats (hex, binary, octal, decimal).
        
        Supported formats:
        - Hex: 0x prefix or 0X prefix (e.g., 0xFF, 0x10)
        - Binary: 0b prefix or 0B prefix (e.g., 0b1010, 0B1111)
        - Octal: 0o prefix or 0O prefix (e.g., 0o77, 0O644)
        - Decimal: plain number (e.g., 42, 100)
        
        Args:
            value: String or int representation of a number
            
        Returns:
            int: Parsed integer value
            
        Raises:
            ValueError: If the input format is invalid
        """
        if isinstance(value, int):
            return value
        
        if not isinstance(value, str):
            raise ValueError(f"Invalid input type: {type(value)}")
        
        value = value.strip()
        
        # Try parsing with Python's built-in int() which handles all prefixes
        try:
            # int() with base 0 auto-detects the base from prefix
            return int(value, 0)
        except ValueError:
            raise ValueError(f"Invalid number format: {value}")
    
    @staticmethod
    def to_hex(value):
        """Convert integer to hexadecimal string with 0x prefix."""
        return hex(value)
    
    @staticmethod
    def to_bin(value):
        """Convert integer to binary string with 0b prefix."""
        return bin(value)
    
    @staticmethod
    def to_oct(value):
        """Convert integer to octal string with 0o prefix."""
        return oct(value)
    
    @staticmethod
    def to_dec(value):
        """Convert integer to decimal string."""
        return str(value)
    
    # Arithmetic operations
    @staticmethod
    def add(a, b):
        """Add two numbers."""
        return Calculator.parse(a) + Calculator.parse(b)
    
    @staticmethod
    def sub(a, b):
        """Subtract b from a."""
        return Calculator.parse(a) - Calculator.parse(b)
    
    # Bitwise operations
    @staticmethod
    def and_op(a, b):
        """Bitwise AND of two numbers."""
        return Calculator.parse(a) & Calculator.parse(b)
    
    @staticmethod
    def or_op(a, b):
        """Bitwise OR of two numbers."""
        return Calculator.parse(a) | Calculator.parse(b)
    
    @staticmethod
    def xor(a, b):
        """Bitwise XOR of two numbers."""
        return Calculator.parse(a) ^ Calculator.parse(b)
    
    @staticmethod
    def not_op(a):
        """Bitwise NOT (complement) of a number."""
        return ~Calculator.parse(a)
    
    @staticmethod
    def shl(a, shift):
        """Shift left: a << shift."""
        return Calculator.parse(a) << Calculator.parse(shift)
    
    @staticmethod
    def shr(a, shift):
        """Shift right: a >> shift."""
        return Calculator.parse(a) >> Calculator.parse(shift)


# Convenience functions for direct use
def parse(value):
    """Parse a number from hex/bin/oct/dec format."""
    return Calculator.parse(value)

def add(a, b):
    """Add two numbers."""
    return Calculator.add(a, b)

def sub(a, b):
    """Subtract b from a."""
    return Calculator.sub(a, b)

def and_op(a, b):
    """Bitwise AND."""
    return Calculator.and_op(a, b)

def or_op(a, b):
    """Bitwise OR."""
    return Calculator.or_op(a, b)

def xor(a, b):
    """Bitwise XOR."""
    return Calculator.xor(a, b)

def not_op(a):
    """Bitwise NOT."""
    return Calculator.not_op(a)

def shl(a, shift):
    """Shift left."""
    return Calculator.shl(a, shift)

def shr(a, shift):
    """Shift right."""
    return Calculator.shr(a, shift)
