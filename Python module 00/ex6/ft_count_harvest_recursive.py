def ft_recursive(day, total):
    if day > total:
        return
    print("Day", day)
    ft_recursive(day + 1, total)


def ft_count_harvest_recursive():
    day = int(input("Days until harvest: "))
    ft_recursive(1, day)
    print("Harvest time!")
