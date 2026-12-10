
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

    import random
    import timeit

    data = [random.randint(-10_000, 10_000) for _ in range(10_000)]
    runs = 10
    total = timeit.timeit(lambda: comb_sort(data.copy()), number=runs)
    print(f"comb_sort: {total / runs * 1000:.3f} ms per run ({runs} runs, n={len(data)})")
