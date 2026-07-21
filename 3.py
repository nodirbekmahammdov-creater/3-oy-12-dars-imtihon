royhat = []
for i in range(1,6):
    son = int(input(f"{i} - son: "))
    royhat.append(son)
print(royhat)
index = 0
katta = royhat[0]
kichik = royhat[0]
for i in royhat:
    if i > katta:
        katta = i
    elif i< kichik:
        kichik = i
for i in range(len(royhat)):
    for j in range(i+1,len(royhat)):
        if royhat[i]>royhat[j]:
            royhat[i],royhat[j] = royhat[j],royhat[i]

print("Osish Tartibaidagi royhat: ",royhat)
print(f"Katta elemaent:{katta}")
print(f"Kichik element:{kichik}")



print("Yana boshqa usuli!")

# Yana bitta yoli

print(f"Katta elemaent:{royhat[-1]}")
print(f"Kichik element:{royhat[0]}")

    

