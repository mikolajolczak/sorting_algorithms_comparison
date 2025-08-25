from typing import List


def selection_sort(unsorted_array: List[int]) -> List[int]:
    """
    Sort a list of integers in ascending order using the selection sort algorithm.

    Args:
        unsorted_array (List[int]): The list of integers to be sorted.

    Returns:
        List[int]: A new list containing the sorted integers.
    """
    # Create a copy of the input list to avoid modifying the original
    sorted_array: List[int] = unsorted_array.copy()

    # Iterate through each element in the array
    for i in range(len(sorted_array)):
        # Assume the current element is the smallest
        smallest: int = sorted_array[i]
        smallest_index: int = i

        # Search for a smaller element in the remaining unsorted part
        for j in range(i, len(sorted_array)):
            if sorted_array[j] < smallest:
                smallest = sorted_array[j]
                smallest_index = j

        # Swap the found smallest element with the current element
        sorted_array[i], sorted_array[smallest_index] = sorted_array[smallest_index], sorted_array[i]

    return sorted_array
