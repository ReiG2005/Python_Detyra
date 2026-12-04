def mbledhja(nr):
    shuma = 0

    while nr > 0:
        shifra = nr % 10
        shuma = shuma + shifra

        print("Shifra eshte:", shifra)
        print("Shuma aktuale eshte:", shuma)

        nr = nr // 10

    return shuma


nr = 532

print("Numri eshte:", nr)

shuma = mbledhja(nr)

print("Shuma perfundimtare eshte:", shuma)
