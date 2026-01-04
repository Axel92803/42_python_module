def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    unit_str = unit
    if (unit == "packets"):
        unit_str = "packets availabe"
        print(f"{seed_type.title()} seeds: {quantity} {unit_str}")
    elif (unit == "grams"):
        unit_str = "grams total"
        print(f"{seed_type.title()} seeds: {quantity} {unit_str}")
    elif (unit == "area"):
        unit_str = "square meters"
        print(f"{seed_type.title()} seeds: covers {quantity} {unit_str}")
    else:
        print("Unknown unit type")
