import unittest

from sorting import (
    bubble_sort,
    quick_sort,
    selection_sort,
    insertion_sort,
    merge_sort,
)


class TestSortingAlgorithms(unittest.TestCase):
    """Набор тестов для алгоритмов сортировки."""

    def setUp(self) -> None:
        self.test_cases = [
            ([], []),
            ([42], [42]),
            ([1, 2, 3, 4, 5], [1, 2, 3, 4, 5]),
            ([5, 4, 3, 2, 1], [1, 2, 3, 4, 5]),
            ([5, 2, 9, 0, 1, 5, 3], [0, 1, 2, 3, 5, 5, 9]),
            ([-3, 5, 0, -8, 1, 10], [-8, -3, 0, 1, 5, 10]),
            ([5, 7, 4, 3, 8, 2], [2, 3, 4, 5, 7, 8]),
        ]
        self.algorithms = [
            bubble_sort,
            quick_sort,
            selection_sort,
            insertion_sort,
            merge_sort,
        ]

    def test_sorting_correctness(self) -> None:
        """Проверка корректности сортировки для всех алгоритмов и наборов данных."""
        for func in self.algorithms:
            for source, expected in self.test_cases:
                with self.subTest(algorithm=func.__name__, source=source):
                    result = func(source)
                    self.assertEqual(result, expected)

    def test_immutability(self) -> None:
        """Проверка, что исходный список не изменяется после сортировки."""
        for func in self.algorithms:
            for source, _ in self.test_cases:
                with self.subTest(algorithm=func.__name__, source=source):
                    original = list(source)
                    _ = func(source)
                    self.assertEqual(source, original)


if __name__ == "__main__":
    unittest.main()

