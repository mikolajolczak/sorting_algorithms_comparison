import time
import random
import gc
from typing import List, Callable, Tuple

from bubble_sort import bubble_sort
from insertion_sort import insertion_sort
from quick_sort import quick_sort
from selection_sort import selection_sort
from merge_sort import merge_sort


def measure_time(sort_func: Callable[[List[int]], List[int]], data: List[int]) -> float:
    """
    Measure the execution time of a given sorting function.

    Args:
        sort_func (Callable[[List[int]], None]): Sorting function that sorts the array in place.
        data (List[int]): Input list of integers to be sorted.

    Returns:
        float: Time taken by the sorting function in seconds.
    """
    # Copy input data so that each algorithm gets the same unsorted array
    arr = data[:]
    start = time.time()
    sort_func(arr)
    end = time.time()
    return end - start


if __name__ == '__main__':
    # Number of elements to sort
    size: int = 5000

    # Generate a random list of integers
    array: List[int] = [random.randint(0, 100000) for _ in range(size)]

    # List of algorithms to benchmark (name, function)
    algorithms: List[Tuple[str, Callable[[List[int]], List[int]]]] = [
        ("Bubble Sort", bubble_sort),
        ("Insertion Sort", insertion_sort),
        ("Quick Sort", quick_sort),
        ("Merge Sort", merge_sort),
        ("Selection Sort", selection_sort),
    ]

    # Disable garbage collector for more consistent timing
    gc.disable()
    for name, func in algorithms:
        duration = measure_time(func, array)
        print(f"{name:15s}: {duration:.6f} s")
    # Re-enable garbage collector
    gc.enable()
