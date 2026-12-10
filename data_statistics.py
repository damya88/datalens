import math


def calculate_mean(numbers):
    total = 0

    # Add all values before dividing by their count
    for number in numbers:
        total += number

    return total / len(numbers)


def calculate_median(numbers):
    sorted_numbers = sorted(numbers)
    size = len(sorted_numbers)
    middle = size // 2

    # The median depends on whether the number of values is odd or even
    if size % 2 == 1:
        return sorted_numbers[middle]

    return (sorted_numbers[middle - 1] + sorted_numbers[middle]) / 2


def calculate_min(numbers):
    smallest = numbers[0]

    # Keep track of the smallest value found so far
    for number in numbers:
        if number < smallest:
            smallest = number

    return smallest


def calculate_max(numbers):
    largest = numbers[0]

    # Compare each value with the current maximum
    for number in numbers:
        if number > largest:
            largest = number

    return largest


def calculate_range(numbers):
    return calculate_max(numbers) - calculate_min(numbers)


def calculate_variance(numbers):
    mean = calculate_mean(numbers)
    total = 0

    # Measure how far each value is from the mean
    for number in numbers:
        total += (number - mean) ** 2

    return total / len(numbers)


def calculate_standard_deviation(numbers):
    return math.sqrt(calculate_variance(numbers))


def analyze_data(numbers):
    # Collect all statistical results in one dictionary
    return {
        "count": len(numbers),
        "mean": calculate_mean(numbers),
        "median": calculate_median(numbers),
        "minimum": calculate_min(numbers),
        "maximum": calculate_max(numbers),
        "range": calculate_range(numbers),
        "variance": calculate_variance(numbers),
        "standard_deviation": calculate_standard_deviation(numbers)
    }