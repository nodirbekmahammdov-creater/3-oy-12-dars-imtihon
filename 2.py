son = int(input("Son kiriting: "))

if son>0:
    sum = 0
    for i in range(1,son+1,2):
        sum += i
    print("Yigindi: ",sum)
else: 
    print("Musbat son kiriting!")