def ft_water_reminder() -> None:
    day: int = int(input("Days since last watering: "))
    if (day > 2):
        print("Water the plants!")
    elif (day <= 2):
        print("Plants are fine")
