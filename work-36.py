#20
#import math
#def TriangleP(A, B):
#    C = math.sqrt(A**2 + B**2)
#    return A + B + C
# Tekshirish
#print(f"Perimetr: {TriangleP(3, 4)}")
#21
#def SumRange(A, B):
#    if A > B:
#        return 0
#    return sum(range(A, B + 1))
# A dan B gacha va B dan C gacha
#A, B, C = 1, 5, 10
#print(f"A dan B gacha: {SumRange(A, B)}")
#print(f"B dan C gacha: {SumRange(B, C)}")
#22
#def Calc(A, B, Op):
#    if Op == 1: return A - B
#    elif Op == 2: return A * B
#    elif Op == 3: return A / B if B != 0 else "Nolga bo'lish mumkin emas"
#    else: return A + B
# N1, N2, N3, N4 amallari uchun
#A, B = 10, 5
#for i in range(1, 5):
#    print(f"Amal {i}: {Calc(A, B, i)}")
#23
#def Quarter(X, Y):
#    if X > 0 and Y > 0: return 1
#    if X < 0 and Y > 0: return 2
#    if X < 0 and Y < 0: return 3
#    if X > 0 and Y < 0: return 4
# 4 ta nuqta uchun
#nuqtalar = [(1, 2), (-3, 4), (-1, -5), (2, -2)]
#for x, y in nuqtalar:
#    print(f"({x}, {y}) nuqta {Quarter(x, y)}-chorakda")
#24
#def Even(K):
#    return K % 2 == 0
# 3 ta son uchun
#sonlar = [12, 7, 20]
#for s in sonlar:
#    print(f"{s} juftmi? {Even(s)}")
#25
#def IsSquare(K):
#    if K < 0: return False
#    ildiz = int(math.sqrt(K))
#    return ildiz * ildiz == K
# 3 ta son uchun
#for s in [16, 20, 25]:
#    print(f"{s} kvadratmi? {IsSquare(s)}")
#26
#def IsPower5(K):
#    if K <= 0: return False
#    while K % 5 == 0:
#        K //= 5
#    return K == 1
# 5 ta sondan nechtasi 5 ning darajasi
#sonlar = [5, 25, 30, 125, 10]
#count = sum(1 for s in sonlar if IsPower5(s))
#print(f"5 ning darajalari soni: {count}")
#27
#def IsPowerN(K, N):
#    if K <= 0 or N <= 1: return K == 1
#    while K % N == 0:
#        K //= N
#    return K == 1
# 5 ta sondan nechtasi N ning darajasi
#N = 3
#sonlar = [3, 9, 10, 27, 81]
#count = sum(1 for s in sonlar if IsPowerN(s, N))
#print(f"{N} ning darajalari soni: {count}")     