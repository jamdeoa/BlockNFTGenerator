# test_blocknftgenerator.py
"""
Tests for BlockNFTGenerator module.
"""

import unittest
from blocknftgenerator import BlockNFTGenerator

class TestBlockNFTGenerator(unittest.TestCase):
    """Test cases for BlockNFTGenerator class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = BlockNFTGenerator()
        self.assertIsInstance(instance, BlockNFTGenerator)
        
    def test_run_method(self):
        """Test the run method."""
        instance = BlockNFTGenerator()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
