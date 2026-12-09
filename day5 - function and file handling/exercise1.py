def get_circle_area(radius=False, diameter=False):
    if radius:
        r = radius
    elif diameter:
        r = diameter / 2
    else:
        raise ValueError("Provide either radius or diameter.")

    return round(3.14 * r * r, 3)


print(get_circle_area(radius=7))
print(get_circle_area(diameter=7))