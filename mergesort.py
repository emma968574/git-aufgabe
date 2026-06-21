import matplotlib.pyplot as plt

def merge_sort(numbers):
    """
    Sort a list using the merge sort algorithm.
    The function modifies the given list directly.
    """

    if len(numbers) <= 1:
        return

    middle_index = len(numbers) // 2
    left_half = numbers[:middle_index]
    right_half = numbers[middle_index:]

    merge_sort(left_half)
    merge_sort(right_half)

    left_index = 0
    right_index = 0
    merged_index = 0

    while left_index < len(left_half) and right_index < len(right_half):

        if left_half[left_index] <= right_half[right_index]:
            numbers[merged_index] = left_half[left_index]
            left_index += 1

        else:
            numbers[merged_index] = right_half[right_index]
            right_index += 1

        merged_index += 1

    while left_index < len(left_half):
        numbers[merged_index] = left_half[left_index]
        left_index += 1
        merged_index += 1

    while right_index < len(right_half):
        numbers[merged_index] = right_half[right_index]
        right_index += 1
        merged_index += 1

def plot_list(numbers, title):

    """
    Plot the values of a list using a bar chart.
    A bar chart is suitable because the list contains
    discrete values and not a continuous time series.
    """

    x_values = range(len(numbers))

    plt.figure()
    plt.bar(x_values, numbers)

    plt.title(title)
    plt.xlabel("Index")
    plt.ylabel("Value")

    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    my_list = [54, 26, 93, 17, 77, 31, 44, 55, 20]

    plot_list(my_list, "Before sorting")

    merge_sort(my_list)

    plot_list(my_list, "After sorting")
