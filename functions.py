import math


def fibonacci(n):
    a, b = (0, 1)
    for i in range(n):
        a, b = (b, a + b)
    return a



def area(r):
    return round(math.pi * r ** 2, 2)


def en_boyuk(a, b, c):
    return max(a, b, c)


def average(values):
    if not values:
        raise ValueError("Empty sequence")
    total = 0
    count = 0
    for i in values:
        total += i
        count += 1
    return total / count


def List1(values, x):
    for i in values:
        if x == i:
            return values.index(x)
    return -1


def cutleri_sec(ededler):
    a = []
    for x in ededler:
        if x % 2 == 0:
            a.append(x)
    return a


def uzun_soz(birinci, ikinci):
    if len(birinci) > len(ikinci):
        return birinci
    elif len(ikinci) == len(birinci):
        return birinci
    else:
        return ikinci


def en_uzun(n):
    longest = ''
    for i in n.split():
        if len(i) > len(longest):
            longest = i
    return longest


if __name__ == "__main__":
    assert fibonacci(0) == 0 and fibonacci(10) == 55
    assert area(3) == 28.27
    assert en_boyuk(-8, -2, -5) == -2
    assert average([2, 4, 6, 8]) == 5
    assert List1([1, 3, 3], 3) == 1
    assert List1([], 3) == -1
    assert cutleri_sec([1, 2, 3, 4]) == [2, 4]
    assert uzun_soz("Bakı", "Gəncə") == "Gəncə"
    assert en_uzun("Python ilə proqramlaşdırma") == "proqramlaşdırma"
    assert en_uzun("") == ""
    print("10 checks passed")
