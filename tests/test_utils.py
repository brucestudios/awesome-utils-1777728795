import unittest
from awesome_utils import (
    reverse_string,
    is_palindrome,
    count_vowels,
    factorial,
    fibonacci,
    flatten_list,
    remove_duplicates,
    chunk_list,
    group_by_key
)

class TestAwesomeUtils(unittest.TestCase):

    def test_reverse_string(self):
        self.assertEqual(reverse_string("hello"), "olleh")
        self.assertEqual(reverse_string(""), "")

    def test_is_palindrome(self):
        self.assertTrue(is_palindrome("A man, a plan, a canal: Panama"))
        self.assertFalse(is_palindrome("hello"))

    def test_count_vowels(self):
        self.assertEqual(count_vowels("Hello World"), 3)
        self.assertEqual(count_vowels("Python"), 1)

    def test_factorial(self):
        self.assertEqual(factorial(0), 1)
        self.assertEqual(factorial(5), 120)
        with self.assertRaises(ValueError):
            factorial(-1)

    def test_fibonacci(self):
        self.assertEqual(fibonacci(0), 0)
        self.assertEqual(fibonacci(1), 1)
        self.assertEqual(fibonacci(10), 55)

    def test_flatten_list(self):
        nested = [1, [2, [3, 4], 5], 6]
        self.assertEqual(flatten_list(nested), [1, 2, 3, 4, 5, 6])

    def test_remove_duplicates(self):
        lst = [1, 2, 2, 3, 4, 4, 5]
        self.assertEqual(remove_duplicates(lst), [1, 2, 3, 4, 5])

    def test_chunk_list(self):
        lst = [1, 2, 3, 4, 5, 6, 7, 8, 9]
        self.assertEqual(chunk_list(lst, 3), [[1, 2, 3], [4, 5, 6], [7, 8, 9]])
        self.assertEqual(chunk_list(lst, 4), [[1, 2, 3, 4], [5, 6, 7, 8], [9]])

    def test_group_by_key(self):
        words = ["apple", "banana", "cherry", "date"]
        grouped = group_by_key(words, len)
        self.assertEqual(grouped, {5: ["apple"], 6: ["banana", "cherry"], 4: ["date"]})

if __name__ == '__main__':
    unittest.main()