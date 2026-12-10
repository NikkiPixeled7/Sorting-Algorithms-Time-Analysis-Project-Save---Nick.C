import random
import timeit

def comb_sort(arr: list) -> list:
    n = len(arr)
    gap = n
    shrink = 1.3
    sorted_flag = False

    while not sorted_flag:
        gap = int(gap / shrink)

        if gap <= 1:
            gap = 1
            sorted_flag = True
        else:
            sorted_flag = False

        i = 0

        while i + gap < n:
            if arr[i] > arr[i + gap]:
                arr[i], arr[i + gap] = arr[i + gap], arr[i]
                sorted_flag = False

            i += 1

    return arr


if __name__ == "__main__":
    sample = [64, 34, 25, 12, 22, 11, 90]

    print("Unsorted:", sample)
    print("Sorted:  ", comb_sort(sample))

    x = 1000000

    data = [random.randint(-x, x-1) for _ in range(x)]
    runs = 15
    times = timeit.repeat(lambda: comb_sort(data.copy()), number=1, repeat=runs)

    print(f"comb_sort ({runs} runs, n={len(data)})")
    print(f"  min: {min(times)} s  |  {min(times) * 1000} ms")
    print(f"  avg: {sum(times) / len(times)} s  |  {sum(times) / len(times) * 1000} ms")
    print(f"  max: {max(times)} s  |  {max(times) * 1000} ms")
