from typing import List


def bubble_sort(unsorted_array: List[int]) -> List[int]:
    """
    Sorts a list of integers in ascending order using the Bubble Sort algorithm.

    Bubble Sort works by repeatedly swapping adjacent elements if they are
    in the wrong order. This process is repeated until the list is sorted.

    Args:
        unsorted_array (List[int]): The list of integers to be sorted.

    Returns:
        List[int]: A new list containing the sorted integers.
    """
    # Create a copy of the original array to avoid modifying it
    sorted_array: List[int] = unsorted_array.copy()

    # Outer loop: runs for each element in the array
    for i in range(len(sorted_array)):
        # Inner loop: compare adjacent elements up to the unsorted portion
        for j in range(0, len(sorted_array) - i - 1):
            # If the current element is greater than the next, swap them
            if sorted_array[j] > sorted_array[j + 1]:
                sorted_array[j], sorted_array[j +
                                              1] = sorted_array[j + 1], sorted_array[j]

    return sorted_array
