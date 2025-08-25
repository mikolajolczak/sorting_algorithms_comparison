from typing import List


def quick_sort(unsorted_array: List[int]) -> List[int]:
    """
    Perform Quick Sort on a list of integers.

    Args:
        unsorted_array (List[int]): The list of integers to be sorted.

    Returns:
        List[int]: A new sorted list containing the same elements as the input.
    """
    # Create a copy of the original array so we don't mutate it
    sorted_array = unsorted_array.copy()

    # Recursively sort the array
    sort(sorted_array, 0, len(sorted_array) - 1)
    return sorted_array


def sort(arr: List[int], l: int, r: int) -> None:
    """
    Recursively sort a subarray using Quick Sort.

    Args:
        arr (List[int]): The list of integers to be sorted in place.
        l (int): Left boundary index of the current subarray.
        r (int): Right boundary index of the current subarray.
    """
    if l < r:
        # Partition the array and get the pivot index
        i = divide_array(arr, l, r)

        # Recursively sort the left part of the pivot
        sort(arr, l, i - 1)

        # Recursively sort the right part of the pivot
        sort(arr, i + 1, r)


def divide_array(arr: List[int], l: int, r: int) -> int:
    """
    Partition the array around a pivot so that elements smaller than the pivot
    are moved to its left, and elements greater or equal are moved to its right.

    Args:
        arr (List[int]): The array being sorted in place.
        l (int): Left boundary index of the subarray.
        r (int): Right boundary index of the subarray.

    Returns:
        int: The final index position of the pivot.
    """
    # Choose the pivot as the middle element
    index = l + (r - l) // 2
    value = arr[index]

    # Move pivot to the end temporarily
    arr[index], arr[r] = arr[r], arr[index]

    # Position where the next smaller element should go
    curr_position = l

    # Reorder elements based on the pivot value
    for i in range(l, r):
        if arr[i] < value:
            arr[i], arr[curr_position] = arr[curr_position], arr[i]
            curr_position += 1

    # Place pivot in its final position
    arr[r], arr[curr_position] = arr[curr_position], arr[r]

    return curr_position
