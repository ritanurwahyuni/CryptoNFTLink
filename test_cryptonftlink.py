# test_cryptonftlink.py
"""
Tests for CryptoNFTLink module.
"""

import unittest
from cryptonftlink import CryptoNFTLink

class TestCryptoNFTLink(unittest.TestCase):
    """Test cases for CryptoNFTLink class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = CryptoNFTLink()
        self.assertIsInstance(instance, CryptoNFTLink)
        
    def test_run_method(self):
        """Test the run method."""
        instance = CryptoNFTLink()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
