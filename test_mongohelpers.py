# test_mongohelpers.py
"""
Tests for mongo-helpers module.
"""

import unittest
from mongohelpers import mongo-helpers

class Testmongo-helpers(unittest.TestCase):
    """Test cases for mongo-helpers class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = mongo-helpers()
        self.assertIsInstance(instance, mongo-helpers)
        
    def test_run_method(self):
        """Test the run method."""
        instance = mongo-helpers()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
