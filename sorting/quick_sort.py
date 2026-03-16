def quick_sort(arr: list) -> list:
    """Быстрая сортировка (Quick Sort)."""
    if len(arr) <= 1:
        return arr.copy()
    element = arr[0]
    left = list(filter(lambda i: i < element, arr))
    center = [i for i in arr if i == element]
    right = list(filter(lambda i: i > element, arr))
    return quick_sort(left) + center + quick_sort(right)

