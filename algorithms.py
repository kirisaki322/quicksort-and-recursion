"""Recursive examples and a three-way QuickSort."""


def fibonacci(n: int) -> int:
    """Return F(n) with F(0) = 0 and F(1) = 1."""
    if type(n) is not int:
        raise TypeError('n must be an integer')
    if n < 0:
        raise ValueError('n must be non-negative')
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def recursive_max(items):
    """Find the maximum by recursively splitting a non-empty list."""
    if not items:
        raise ValueError('the list must not be empty')

    def find(start, stop):
        if stop - start == 1:
            return items[start]
        middle = (start + stop) // 2
        return max(find(start, middle), find(middle, stop))

    return find(0, len(items))


def quicksort(items):
    """Return a sorted copy using three-way partitioning."""
    result = list(items)

    def sort(left, right):
        while left < right:
            pivot = result[(left + right) // 2]
            less, current, greater = left, left, right
            while current <= greater:
                if result[current] < pivot:
                    result[less], result[current] = result[current], result[less]
                    less += 1
                    current += 1
                elif pivot < result[current]:
                    result[current], result[greater] = result[greater], result[current]
                    greater -= 1
                else:
                    current += 1

            # Recurse into the smaller partition to bound call-stack depth.
            if less - left < right - greater:
                sort(left, less - 1)
                left = greater + 1
            else:
                sort(greater + 1, right)
                right = less - 1

    sort(0, len(result) - 1)
    return result
