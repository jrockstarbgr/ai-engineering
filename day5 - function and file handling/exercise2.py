def convert_temperature(temperature, unit):
    if unit == "C":
        return temperature * 9 / 5 + 32
    elif unit == "F":
        return (temperature - 32) * 5 / 9
    else:
        print("Unit invalid")


print(convert_temperature(20, "C")) 
print(convert_temperature(68, "F"))