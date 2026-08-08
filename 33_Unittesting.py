#unit testing is used to test small parts (units) of your code to ensure they work correctly

#Basic idea
    #1.Write test cases for your functions
    #2.Check expected output vs actual output
    #3.Automatically verify correctness

import unittest

def add(a,b):
    return a+b

class TestMath(unittest.TestCase):

    def test_add(self):
        self.assertEqual(add(2,3) , 5)

if __name__ == "__main__":
    unittest.main()


#Common Assertion Methods
# Method	                    |          Purpose
#------------------------------------------------------------------
# assertEqual(a, b)	            |        Check if equal
# assertNotEqual(a, b)	        |        Check if not equal
# assertTrue(x)	                |        Check if true
# assertFalse(x)	            |        Check if false
# assertIsNone(x)	            |        Check if None

#Why Use Unit Testing?
        #1.Finds bugs early
        #2.Improves code quality
        #3.Helps in debugging
        #4.Useful in placements & real projects
