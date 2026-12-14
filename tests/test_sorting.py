import unittest

from utils.sorting import bingosort, mergesort


class TestSorting(unittest.TestCase):
    """
    Unit tests for mergesort and bingosort utility functions.
    """

    def test_mergesort_basic(self):
        """
        Tests mergesort on empty, single-element, duplicate, ascending, and descending lists.
        """
        self.assertEqual(mergesort([]), [])
        self.assertEqual(mergesort([42]), [42])
        self.assertEqual(mergesort([5, 2, 9, 1, 5, 6]), [1, 2, 5, 5, 6, 9])
        self.assertEqual(mergesort([5, 2, 9, 1, 5, 6], reverse=True), [9, 6, 5, 5, 2, 1])

    def test_mergesort_key_and_stability(self):
        """
        Tests mergesort with a custom key function and verifies sort stability.
        """
        items = [("Ana", 2), ("Bob", 1), ("Ana", 1), ("Dan", 1)]
        sorted_items = mergesort(items, key=lambda x: x[0])
        self.assertEqual(sorted_items, [("Ana", 2), ("Ana", 1), ("Bob", 1), ("Dan", 1)])

    def test_bingosort_basic(self):
        """
        Tests bingosort on empty, single-element, duplicate, ascending, and descending lists.
        """
        self.assertEqual(bingosort([]), [])
        self.assertEqual(bingosort([42]), [42])
        self.assertEqual(bingosort([5, 2, 9, 1, 5, 6]), [1, 2, 5, 5, 6, 9])
        self.assertEqual(bingosort([5, 2, 9, 1, 5, 6], reverse=True), [9, 6, 5, 5, 2, 1])

    def test_bingosort_with_key_and_does_not_mutate_input(self):
        """
        Tests bingosort with a custom key function and verifies the input list is not mutated.
        """
        original = [{"name": "Matei", "grade": 8}, {"name": "Ana", "grade": 10}, {"name": "Ana", "grade": 7}]
        sorted_asc = bingosort(original, key=lambda x: (x["name"], x["grade"]))
        self.assertEqual(
            sorted_asc,
            [{"name": "Ana", "grade": 7}, {"name": "Ana", "grade": 10}, {"name": "Matei", "grade": 8}]
        )
        self.assertEqual(original[0]["name"], "Matei")


if __name__ == '__main__':
    unittest.main()