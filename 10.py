filename = "mevalar.txt"
harf = input("Mevani harfni kiriting: ").lower()
topildi = False
with open(filename, "r") as f:
    for qator in f:
        meva = qator.strip()
        if meva[0] == harf:
            print(meva)
            topildi = True
if not topildi:
    print("Bunday meva topilmadi!")
    