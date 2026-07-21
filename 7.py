def yigindi(sonlar):
    if len(sonlar) == 0:
        return 0
    return sonlar[0]+yigindi(sonlar[1:])
print(yigindi([3, 7, 2, 9, 1]))
print(yigindi([10, 20, 30]))