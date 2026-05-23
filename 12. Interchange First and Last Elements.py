def swap_ends(lst):
    if len(lst) >= 2:
        lst[0], lst[-1] = lst[-1], lst[0]
    return lst

print(swap_ends([1, 2, 3, 4]))