def kvadrat(n):
    return n**2
def kub(n):
    return n**3
n = [1,2,3,4,5]
print("|--------|-----------------|-----------------|")
print(f"|  {'Son':^5} |    {'Kvadrat':^10}   | {'Kub':^5}           |")
print("|--------|-----------------|-----------------|")
for i in n:
    print(f"| {i:^5}  |  {kvadrat(i):^10}     | {kub(i):^15} |")
   