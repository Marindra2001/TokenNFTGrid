# test_tokennftgrid.py
"""
Tests for TokenNFTGrid module.
"""

import unittest
from tokennftgrid import TokenNFTGrid

class TestTokenNFTGrid(unittest.TestCase):
    """Test cases for TokenNFTGrid class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = TokenNFTGrid()
        self.assertIsInstance(instance, TokenNFTGrid)
        
    def test_run_method(self):
        """Test the run method."""
        instance = TokenNFTGrid()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
