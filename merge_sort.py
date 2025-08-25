from typing import List


def merge_sort(unsorted_array: List[int]) -> List[int]:
    """
    Perform merge sort on a given list of integers.

    Args:
        unsorted_array (List[int]): The input list of integers to be sorted.

    Returns:
        List[int]: A new list containing the sorted integers.
    """
    # Create a copy so the original array is not modified directly
    sorted_array = unsorted_array.copy()

    # Base case: a list with 0 or 1 element is already sorted
    if len(sorted_array) <= 1:
        return sorted_array

    # Split the array into two halves
    middle = len(sorted_array) // 2
    left = merge_sort(sorted_array[:middle])   # Recursively sort left half
    right = merge_sort(sorted_array[middle:])  # Recursively sort right half

    # Merge the sorted halves
    return merge(left, right, sorted_array)


def merge(left: List[int], right: List[int], array: List[int]) -> List[int]:
    """
    Merge two sorted lists (left and right) into a single sorted list.

    Args:
        left (List[int]): The left half, already sorted.
        right (List[int]): The right half, already sorted.
        array (List[int]): The array used to store the merged result.

    Returns:
        List[int]: The merged and sorted array.
    """
    left_length = len(left)
    right_length = len(right)

    i, j, k = 0, 0, 0  # i -> left index, j -> right index, k -> array index

    # Merge elements from left and right while both have elements left
    while i < left_length and j < right_length:
        if left[i] <= right[j]:
            array[k] = left[i]
            i += 1
        else:
            array[k] = right[j]
            j += 1
        k += 1

    # Copy any remaining elements from left
    while i < left_length:
        array[k] = left[i]
        i += 1
        k += 1

    # Copy any remaining elements from right
    while j < right_length:
        array[k] = right[j]
        j += 1
        k += 1

    return array
