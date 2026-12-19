# test_blocknftidentity.py
"""
Tests for BlockNFTIdentity module.
"""

import unittest
from blocknftidentity import BlockNFTIdentity

class TestBlockNFTIdentity(unittest.TestCase):
    """Test cases for BlockNFTIdentity class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = BlockNFTIdentity()
        self.assertIsInstance(instance, BlockNFTIdentity)
        
    def test_run_method(self):
        """Test the run method."""
        instance = BlockNFTIdentity()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
