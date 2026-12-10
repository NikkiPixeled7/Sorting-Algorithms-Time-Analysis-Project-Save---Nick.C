import timeit
import random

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
    sample = [
        34, 7, 23, 32, 5, 62, 78, 12, 0,
        -4, 19, 88, 3, 45, 11, 29, 1
    ]

    print("Unsorted:", sample)
    print("Sorted:  ", msd_radix_sort(sample))

    x = 100

    data = [random.randint(-x, x-1) for _ in range(x)]
    runs = 15
    times = timeit.repeat(lambda: msd_radix_sort(data.copy()), number=1, repeat=runs)

    lo, avg, hi = min(times), sum(times) / len(times), max(times)
    print(f"introsort ({runs} runs, n={len(data)})")
    print(f"  min: {lo} s  |  {lo * 1000} ms")
    print(f"  avg: {avg} s  |  {avg * 1000} ms")
    print(f"  max: {hi} s  |  {hi * 1000} ms")
