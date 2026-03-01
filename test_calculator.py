"""Unit tests for the programmer calculator."""

import unittest
from calculator import Calculator, parse, add, sub, and_op, or_op, xor, not_op, shl, shr


class TestNumberParsing(unittest.TestCase):
    """Test number parsing from various formats."""
    
    def test_parse_decimal(self):
        """Test parsing decimal numbers."""
        self.assertEqual(Calculator.parse("42"), 42)
        self.assertEqual(Calculator.parse("100"), 100)
        self.assertEqual(Calculator.parse("0"), 0)
        self.assertEqual(parse("255"), 255)
    
    def test_parse_hexadecimal(self):
        """Test parsing hexadecimal numbers."""
        self.assertEqual(Calculator.parse("0xFF"), 255)
        self.assertEqual(Calculator.parse("0x10"), 16)
        self.assertEqual(Calculator.parse("0XAB"), 171)
        self.assertEqual(Calculator.parse("0x0"), 0)
        self.assertEqual(parse("0xDEADBEEF"), 3735928559)
    
    def test_parse_binary(self):
        """Test parsing binary numbers."""
        self.assertEqual(Calculator.parse("0b1010"), 10)
        self.assertEqual(Calculator.parse("0b1111"), 15)
        self.assertEqual(Calculator.parse("0B1100"), 12)
        self.assertEqual(Calculator.parse("0b0"), 0)
        self.assertEqual(parse("0b11111111"), 255)
    
    def test_parse_octal(self):
        """Test parsing octal numbers."""
        self.assertEqual(Calculator.parse("0o77"), 63)
        self.assertEqual(Calculator.parse("0o10"), 8)
        self.assertEqual(Calculator.parse("0O755"), 493)
        self.assertEqual(Calculator.parse("0o0"), 0)
        self.assertEqual(parse("0o644"), 420)
    
    def test_parse_integer_passthrough(self):
        """Test that integers are passed through unchanged."""
        self.assertEqual(Calculator.parse(42), 42)
        self.assertEqual(Calculator.parse(0), 0)
        self.assertEqual(Calculator.parse(-10), -10)
    
    def test_parse_invalid_format(self):
        """Test that invalid formats raise ValueError."""
        with self.assertRaises(ValueError):
            Calculator.parse("not_a_number")
        with self.assertRaises(ValueError):
            Calculator.parse("0xGHI")
        with self.assertRaises(ValueError):
            Calculator.parse("0b2")
        with self.assertRaises(ValueError):
            Calculator.parse("0o8")


class TestNumberConversion(unittest.TestCase):
    """Test number conversion to various formats."""
    
    def test_to_hex(self):
        """Test conversion to hexadecimal."""
        self.assertEqual(Calculator.to_hex(255), "0xff")
        self.assertEqual(Calculator.to_hex(16), "0x10")
        self.assertEqual(Calculator.to_hex(0), "0x0")
    
    def test_to_bin(self):
        """Test conversion to binary."""
        self.assertEqual(Calculator.to_bin(10), "0b1010")
        self.assertEqual(Calculator.to_bin(15), "0b1111")
        self.assertEqual(Calculator.to_bin(0), "0b0")
    
    def test_to_oct(self):
        """Test conversion to octal."""
        self.assertEqual(Calculator.to_oct(63), "0o77")
        self.assertEqual(Calculator.to_oct(8), "0o10")
        self.assertEqual(Calculator.to_oct(0), "0o0")
    
    def test_to_dec(self):
        """Test conversion to decimal."""
        self.assertEqual(Calculator.to_dec(255), "255")
        self.assertEqual(Calculator.to_dec(0), "0")
        self.assertEqual(Calculator.to_dec(-42), "-42")


class TestArithmeticOperations(unittest.TestCase):
    """Test arithmetic operations."""
    
    def test_add_decimal(self):
        """Test addition with decimal numbers."""
        self.assertEqual(Calculator.add(10, 20), 30)
        self.assertEqual(Calculator.add(0, 0), 0)
        self.assertEqual(Calculator.add(-5, 10), 5)
        self.assertEqual(add(100, 200), 300)
    
    def test_add_mixed_formats(self):
        """Test addition with mixed number formats."""
        self.assertEqual(Calculator.add("0x10", "0b1010"), 26)  # 16 + 10
        self.assertEqual(Calculator.add("0o10", "8"), 16)  # 8 + 8
        self.assertEqual(Calculator.add("0xFF", "1"), 256)  # 255 + 1
    
    def test_sub_decimal(self):
        """Test subtraction with decimal numbers."""
        self.assertEqual(Calculator.sub(20, 10), 10)
        self.assertEqual(Calculator.sub(0, 0), 0)
        self.assertEqual(Calculator.sub(5, 10), -5)
        self.assertEqual(sub(200, 100), 100)
    
    def test_sub_mixed_formats(self):
        """Test subtraction with mixed number formats."""
        self.assertEqual(Calculator.sub("0x20", "0b10000"), 16)  # 32 - 16
        self.assertEqual(Calculator.sub("0o20", "8"), 8)  # 16 - 8
        self.assertEqual(Calculator.sub("0xFF", "0xF"), 240)  # 255 - 15


class TestBitwiseOperations(unittest.TestCase):
    """Test bitwise operations."""
    
    def test_and(self):
        """Test bitwise AND."""
        self.assertEqual(Calculator.and_op(12, 10), 8)  # 0b1100 & 0b1010 = 0b1000
        self.assertEqual(Calculator.and_op("0xFF", "0x0F"), 15)  # 255 & 15 = 15
        self.assertEqual(Calculator.and_op("0b1111", "0b1010"), 10)
        self.assertEqual(and_op(7, 3), 3)
    
    def test_or(self):
        """Test bitwise OR."""
        self.assertEqual(Calculator.or_op(12, 10), 14)  # 0b1100 | 0b1010 = 0b1110
        self.assertEqual(Calculator.or_op("0xF0", "0x0F"), 255)  # 240 | 15 = 255
        self.assertEqual(Calculator.or_op("0b1100", "0b0011"), 15)
        self.assertEqual(or_op(4, 2), 6)
    
    def test_xor(self):
        """Test bitwise XOR."""
        self.assertEqual(Calculator.xor(12, 10), 6)  # 0b1100 ^ 0b1010 = 0b0110
        self.assertEqual(Calculator.xor("0xFF", "0xFF"), 0)  # Same values = 0
        self.assertEqual(Calculator.xor("0b1010", "0b0101"), 15)
        self.assertEqual(xor(5, 3), 6)
    
    def test_not(self):
        """Test bitwise NOT (complement)."""
        self.assertEqual(Calculator.not_op(0), -1)  # ~0 = -1 (two's complement)
        self.assertEqual(Calculator.not_op(1), -2)  # ~1 = -2
        self.assertEqual(Calculator.not_op(-1), 0)  # ~-1 = 0
        self.assertEqual(Calculator.not_op("0xFF"), -256)  # ~255 = -256
        self.assertEqual(not_op(10), -11)
    
    def test_shl(self):
        """Test left shift."""
        self.assertEqual(Calculator.shl(1, 3), 8)  # 1 << 3 = 8
        self.assertEqual(Calculator.shl(5, 2), 20)  # 5 << 2 = 20
        self.assertEqual(Calculator.shl("0b1010", "2"), 40)  # 10 << 2 = 40
        self.assertEqual(shl(1, 8), 256)
    
    def test_shr(self):
        """Test right shift."""
        self.assertEqual(Calculator.shr(8, 3), 1)  # 8 >> 3 = 1
        self.assertEqual(Calculator.shr(20, 2), 5)  # 20 >> 2 = 5
        self.assertEqual(Calculator.shr("0xFF", "4"), 15)  # 255 >> 4 = 15
        self.assertEqual(shr(256, 8), 1)


class TestEdgeCases(unittest.TestCase):
    """Test edge cases and boundary conditions."""
    
    def test_zero_operations(self):
        """Test operations with zero."""
        self.assertEqual(Calculator.add(0, 0), 0)
        self.assertEqual(Calculator.sub(0, 0), 0)
        self.assertEqual(Calculator.and_op(0, 0xFF), 0)
        self.assertEqual(Calculator.or_op(0, 0xFF), 255)
        self.assertEqual(Calculator.xor(0, 0), 0)
        self.assertEqual(Calculator.shl(0, 10), 0)
        self.assertEqual(Calculator.shr(0, 10), 0)
    
    def test_negative_numbers(self):
        """Test operations with negative numbers."""
        self.assertEqual(Calculator.add(-5, -10), -15)
        self.assertEqual(Calculator.sub(-5, -10), 5)
        # Bitwise operations on negative numbers use two's complement
        self.assertEqual(Calculator.and_op(-1, 0xFF), 255)
    
    def test_large_numbers(self):
        """Test operations with large numbers."""
        large = 0xFFFFFFFF  # 4294967295
        self.assertEqual(Calculator.add(large, 1), 4294967296)
        self.assertEqual(Calculator.and_op(large, large), large)
        self.assertEqual(Calculator.shl(1, 32), 4294967296)


if __name__ == "__main__":
    unittest.main()
