sonlar = [-15, 8, -3, 22, -11, 5, 17, -9]
print(list(filter(lambda x : x>10 , list(map(lambda x: x if x>0 else (-1)*x ,sonlar )))))
