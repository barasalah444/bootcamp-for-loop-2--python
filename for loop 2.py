# 1. Biggie Size
def biggie_size(lst):
    for i in range(len(lst)):
        if lst[i] > 0:
            lst[i] = "big"
    return lst

# 2. Count Positives
def count_positives(lst):
    count = 0
    for num in lst:
        if num > 0:
            count += 1
    if len(lst) > 0:
        lst[len(lst) - 1] = count
    return lst

# 3. Sum Total
def sum_total(lst):
    total = 0
    for num in lst:
        total += num
    return total

# 4. Average
def average(lst):
    if len(lst) == 0:
        return 0
    total = 0
    for num in lst:
        total += num
    return total / len(lst)

# 5. Length
def length(lst):
    count = 0
    for num in lst:
        count += 1
    return count