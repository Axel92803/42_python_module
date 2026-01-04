def ft_count_harvest_recursive():
    d_tot = int(input("Days until harvest: "))

    def recursive_count(day):
        if (day <= d_tot):
            print(f"Day {day}")
            recursive_count(day + 1)
        else:
            print("Harvest time!")
    recursive_count(1)