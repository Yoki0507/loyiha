import math

print("1bo'lim: oddiy kalkulyador")
a=float(input("1-son: "))
b=float(input("2-son: "))

print("yig'indi:", a+b)
print("ayirma:", a-b)
print("ko'paytma:", a*b)
print("bo'linma:", a/b)

print("\n2bo'lim: math moduli bilan ishlash")
x=float(input("son kiriting: "))

print("ildiz:", math.sqrt(x))
print("kvadrad:", x**2)
print("pi bilan:", x*math.pi)

print("\n3-bo'lim: matn tahlili")
matn = input("Matn: ")

print("uzunlig:", len(matn))
print("katta:", matn.upper())
print("kichig:", matn.lower())
print("so'zlar soni:", len(matn.split()))