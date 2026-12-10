
import math
import random
import timeit

def introsort(arr: list) -> list:
    if len(arr) <= 1:
        return arr

    depth_limit = 2 * math.floor(math.log2(len(arr)))

    _introsort(arr, 0, len(arr) - 1, depth_limit)

    return arr


def _introsort(arr, low, high, depth_limit):
    size = high - low + 1

    if size <= 1:
        return

    if size <= 16:
        _insertion_sort(arr, low, high)
        return

    if depth_limit == 0:
        _heapsort(arr, low, high)
        return

    pivot = _partition(arr, low, high)

    _introsort(arr, low, pivot - 1, depth_limit - 1)
    _introsort(arr, pivot + 1, high, depth_limit - 1)


def _partition(arr, low, high):
    pivot = arr[high]

    i = low

    for j in range(low, high):
        if arr[j] <= pivot:
            arr[i], arr[j] = arr[j], arr[i]
            i += 1

    arr[i], arr[high] = arr[high], arr[i]

    return i


def _insertion_sort(arr, low, high):
    for i in range(low + 1, high + 1):
        key = arr[i]
        j = i - 1

        while j >= low and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key


def _heapsort(arr, low, high):
    n = high - low + 1

    for i in range(n // 2 - 1, -1, -1):
        _heapify(arr, low, n, i)

    for i in range(n - 1, 0, -1):
        arr[low], arr[low + i] = arr[low + i], arr[low]

        _heapify(arr, low, i, 0)


def _heapify(arr, low, n, i):
    largest = i

    left = 2 * i + 1
    right = 2 * i + 2

    if left < n and arr[low + left] > arr[low + largest]:
        largest = left

    if right < n and arr[low + right] > arr[low + largest]:
        largest = right

    if largest != i:
        arr[low + i], arr[low + largest] = (
            arr[low + largest], arr[low + i]
        )

        _heapify(arr, low, n, largest)


if __name__ == "__main__":
    sample = [
        34, 7, 23, 32, 5, 62, 78, 12, 0,
        -4, 19, 88, 3, 45, 11, 29, 1
    ]

    print("Unsorted:", sample)
    print("Sorted:  ", introsort(sample))

    x = 100

    data = [random.randint(-x, x-1) for _ in range(x)]
    runs = 10
    times = timeit.repeat(lambda: introsort(data.copy()), number=1, repeat=runs)

    lo, avg, hi = min(times), sum(times) / len(times), max(times)
    print(f"introsort ({runs} runs, n={len(data)})")
    print(f"  min: {lo} s  |  {lo * 1000} ms")
    print(f"  avg: {avg} s  |  {avg * 1000} ms")
    print(f"  max: {hi} s  |  {hi * 1000} ms")
