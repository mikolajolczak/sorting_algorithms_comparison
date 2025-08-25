from typing import List


def insertion_sort(unsorted_array: List[int]) -> List[int]:
    """
    Sorts a list of integers using the Insertion Sort algorithm.

    Insertion Sort works by iterating through the array and inserting
    each element into its correct position relative to the already
    sorted portion of the list.

    Args:
        unsorted_array (List[int]): A list of integers to be sorted.

    Returns:
        List[int]: A new list containing the sorted integers.
    """
    # Make a copy to avoid mutating the original list
    sorted_array = unsorted_array.copy()

    # Iterate from the second element to the end of the list
    for i in range(1, len(sorted_array)):
        # The item to insert into the sorted portion
        inserted_item = sorted_array[i]
        j = i - 1

        # Shift elements of the sorted portion to the right
        # until the correct position for inserted_item is found
        while j >= 0 and inserted_item < sorted_array[j]:
            sorted_array[j + 1] = sorted_array[j]
            j -= 1

        # Place the inserted_item in its correct position
        sorted_array[j + 1] = inserted_item

    return sorted_array
