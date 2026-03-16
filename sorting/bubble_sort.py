def bubble_sort(arr: list) -> list:
    """Пузырьковая сортировка (Bubble Sort)."""
    result = arr.copy()
    n = len(result)
    for run in range(n - 1):
        for i in range(n - 1 - run):
            if result[i] > result[i + 1]:
                result[i], result[i + 1] = result[i + 1], result[i]
    return result

