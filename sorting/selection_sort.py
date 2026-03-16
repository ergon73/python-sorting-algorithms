def selection_sort(arr: list) -> list:
    """Сортировка выбором (Selection Sort)."""
    result = arr.copy()
    for i in range(len(result)):
        min_index = i
        for j in range(i + 1, len(result)):
            if result[j] < result[min_index]:
                min_index = j
        result[i], result[min_index] = result[min_index], result[i]
    return result

