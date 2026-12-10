
def msd_radix_sort(nums: list[int], exp: int | None = None) -> list[int]:
    if len(nums) <= 1:
        return nums[:]

    if exp is None:
        negative_nums = [-num for num in nums if num < 0]
        positive_nums = [num for num in nums if num >= 0]

        if negative_nums:
            max_negative = max(negative_nums)
            negative_exp = 1

            while max_negative // negative_exp >= 10:
                negative_exp *= 10

            negative_nums = msd_radix_sort(
                negative_nums, negative_exp
            )
            negative_nums.reverse()
        if positive_nums:
            max_positive = max(positive_nums)
            positive_exp = 1

            while max_positive // positive_exp >= 10:
                positive_exp *= 10

            positive_nums = msd_radix_sort(
                positive_nums, positive_exp
            )

        negative_nums = [-num for num in negative_nums]

        return negative_nums + positive_nums

    if exp == 0:
        return nums[:]

    buckets: list[list[int]] = [[] for _ in range(10)]

    for num in nums:
        digit = (num // exp) % 10
        buckets[digit].append(num)

    result: list[int] = []

    for bucket in buckets:
        if bucket:
            result.extend(msd_radix_sort(bucket, exp // 10))

    return result


if __name__ == "__main__":
    sample = [170, 45, 75, 90, 802, 24, 2, 66, -45, -10, 0]

    print("Unsorted:", sample)
    print("Sorted:  ", msd_radix_sort(sample))


    import random
    import timeit

    data = [random.randint(-10_000, 10_000) for _ in range(10_000)]
    runs = 10
    total = timeit.timeit(lambda: msd_radix_sort(data.copy()), number=runs)
    print(f"msd_radix_sort: {total / runs * 1000:.3f} ms per run ({runs} runs, n={len(data)})")
