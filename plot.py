import random
import statistics
import time

import matplotlib.pyplot as plt


def main():
    # Usage: Insertion Sort, Bubble Sort, Merge Sort, Binary Search
    test = "Insertion Sort"
    # set initial test array. i.e. this will test n=10, n=100, n=1000, ...
    runs = []
    max_n = 1000
    while max_n != 0:
        runs.insert(0, max_n)
        max_n = max_n - 10
    # Function start
    no_means = 5  # how many times to run each sort per array item for a good average
    times = []

    for r in range(len(runs)):
        raw_times = []
        for m in range(no_means):
            a = list(range(runs[r]))
            arr = a[:]
            random.shuffle(arr)
            if test == "Insertion Sort":
                raw_times.append(insertion_sort(arr))
            if test == "Bubble Sort":
                raw_times.append(bubble_sort(arr))
            if test == "Merge Sort":
                start = time.perf_counter_ns()
                merge_sort(arr)
                end = time.perf_counter_ns()
                raw_times.append((end - start) / 1e6)
            if test == "Binary Search":
                num = random.randint(0, a[-1])
                raw_times.append(binary_search(num, a))
        times.append(statistics.mean(raw_times))

    fig, ax = plt.subplots()
    ax.plot(runs, times)
    ax.set_xlabel("n")
    ax.set_ylabel("Time (ms)")
    ax.set_title(f"{test} Runtime vs Input Size")
    plt.show()


def insertion_sort(array):
    n = len(array)
    # Start time
    start = time.perf_counter_ns()

    # Insertion sort algorithm
    for i in range(1, n):
        key = array[i]
        j = i - 1
        while j >= 0 and array[j] > key:
            array[j + 1] = array[j]
            j -= 1
        array[j + 1] = key

    # end time
    end = time.perf_counter_ns()
    elapsed_ms = (end - start) / 1e6  # convert to ms
    return elapsed_ms


def bubble_sort(array):
    n = len(array)
    # Start time
    start = time.perf_counter_ns()

    # Bubble sort algorithm
    for i in range(1, n):
        swapped = False
        for j in range(0, n - i - 1):
            if array[j] > array[j + 1]:
                array[j], array[j + 1] = array[j + 1], array[j]
                swapped = True
        if not swapped:
            break

    end = time.perf_counter_ns()
    elapsed_ms = (end - start) / 1e6
    return elapsed_ms


def merge_sort(array):
    if len(array) <= 1:
        return array[:]
    mid = len(array) // 2
    left = merge_sort(array[:mid])
    right = merge_sort(array[mid:])
    i = j = 0
    out = []

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            j += 1
    out.extend(left[i:])
    out.extend(right[j:])

    return out


def binary_search(number, array):
    low = 0
    high = len(array) - 1

    start = time.perf_counter_ns()

    while low <= high:
        mid = (low + high) // 2
        guess = array[mid]
        if guess == number:
            break
        elif guess > number:
            high = mid - 1
        else:
            low = mid + 1

    end = time.perf_counter_ns()
    elapsed_ms = (end - start) / 1e6  # convert to ms
    return elapsed_ms


main()
