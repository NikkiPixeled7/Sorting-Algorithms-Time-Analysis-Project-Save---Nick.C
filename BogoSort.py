import random
import timeit


def is_sorted(arr: list) -> bool:
    for i in range(len(arr) - 1):
        if arr[i] > arr[i + 1]:
            return False

    return True


def bogo_sort(arr: list) -> list:
    while not is_sorted(arr):
        random.shuffle(arr)

    return arr


if __name__ == "__main__":
    sample = [5, 3, 8, 1, 9, 2]

    print("Unsorted:", sample)
    print("Sorted:  ", bogo_sort(sample))

    x = 1000

    data = [random.randint(-x, x-1) for _ in range(x)]
    runs = 15
    times = timeit.repeat(lambda: bogo_sort(data.copy()), number=1, repeat=runs)

    lo, avg, hi = min(times), sum(times) / len(times), max(times)
    print(f"bogo_sort ({runs} runs, n={len(data)})")
    print(f"  max: {hi} s  |  {hi * 1000} ms")
