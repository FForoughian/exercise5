"""
Merge Sort Visualization

This program demonstrates the Merge Sort algorithm by sorting a list of
numbers in ascending order. It displays two scatter plots using Matplotlib:
one before sorting and one after sorting.

Author: Your Name
Date: YYYY-MM-DD
"""

import matplotlib.pyplot as plt


def assign_element(target_list, target_index, source_list, source_index):
    """
    Copy a single element from a source list to a target list.

    Args:
        target_list (list): The list receiving the copied value.
        target_index (int): The index in the target list where the value
            will be stored.
        source_list (list): The list containing the value to copy.
        source_index (int): The index of the value in the source list.
    """
    target_list[target_index] = source_list[source_index]


def merge_sort(numbers):
    """
    Sort a list in ascending order using the Merge Sort algorithm.

    Merge Sort is a divide-and-conquer algorithm that recursively splits
    the list into two halves, sorts each half, and then merges the sorted
    halves back together.

    Args:
        numbers (list): A list of numbers to be sorted.

    Returns:
        None: The list is sorted in place.
    """
    if len(numbers) <= 1:
        return

    # Divide the list into two halves.
    middle = len(numbers) // 2
    left_half = numbers[:middle]
    right_half = numbers[middle:]

    # Recursively sort each half.
    merge_sort(left_half)
    merge_sort(right_half)

    left_index = 0
    right_index = 0
    merged_index = 0

    # Merge the two sorted halves.
    while left_index < len(left_half) and right_index < len(right_half):
        if left_half[left_index] <= right_half[right_index]:
            assign_element(
                numbers,
                merged_index,
                left_half,
                left_index,
            )
            left_index += 1
        else:
            assign_element(
                numbers,
                merged_index,
                right_half,
                right_index,
            )
            right_index += 1

        merged_index += 1

    # Copy any remaining elements from the left half.
    while left_index < len(left_half):
        assign_element(
            numbers,
            merged_index,
            left_half,
            left_index,
        )
        left_index += 1
        merged_index += 1

    # Copy any remaining elements from the right half.
    while right_index < len(right_half):
        assign_element(
            numbers,
            merged_index,
            right_half,
            right_index,
        )
        right_index += 1
        merged_index += 1


def main():
    """
    Execute the Merge Sort demonstration.

    This function creates a sample list of numbers, displays a scatter plot
    before sorting, performs Merge Sort, and then displays another scatter
    plot showing the sorted data.
    """
    numbers = [54, 26, 93, 17, 77, 31, 44, 55, 20]
    indices = range(len(numbers))

    # Display the unsorted data.
    plt.figure(figsize=(6, 4))
    plt.scatter(indices, numbers, label="Unsorted Data")
    plt.xlabel("Index")
    plt.ylabel("Value")
    plt.title("Numbers Before Merge Sort")
    plt.legend()
    plt.grid(True)
    plt.show()

    # Sort the list.
    merge_sort(numbers)

    # Display the sorted data.
    plt.figure(figsize=(6, 4))
    plt.scatter(indices, numbers, label="Sorted Data")
    plt.xlabel("Index")
    plt.ylabel("Value")
    plt.title("Numbers After Merge Sort")
    plt.legend()
    plt.grid(True)
    plt.show()


if __name__ == "__main__":
    main()